from copy import deepcopy

from flask import request
from flask_jwt_extended import get_current_user, jwt_required

from apps.core.utils.responses import JsonResponse
from apps.system.extentions import db
from apps.system.orms import RightsORM

from . import system_api


@system_api.get("/rights")
@system_api.get("/rights/treetable")
def get_list_with_treetable():
    page = request.args.get("page", type=int, default=1)
    per_page = request.args.get("per_page", type=int, default=10)

    q = db.select(RightsORM).where(RightsORM.type == "menu")
    pages = db.paginate(q, page=page, per_page=per_page, error_out=False)

    ret = []

    # 构建树状表格的数据
    for page in pages.items:
        data = page.as_json()
        data["children"] = []
        for child in page.children:
            child_data = child.as_json()
            if child.children:
                child_data["children"] = [
                    sub_child.as_json() for sub_child in child.children
                ]
                child_data["children"].sort(key=lambda x: x["sort"])
                child_data["isParent"] = True

            data["children"].append(child_data)
            data["isParent"] = True
        data["children"].sort(key=lambda x: x["sort"])
        ret.append(data)
    ret.sort(key=lambda x: x["sort"])
    return JsonResponse().set_table_info(pages).set_body(ret).ok()


@system_api.post("/rights")
@jwt_required()
def create_rights():
    data = request.get_json()
    if not data.get("pid"):
        data["pid"] = 0
    if data.get("sort") in ("", None):
        data["sort"] = 0
    data.pop("create_at", None)
    rights_obj = RightsORM(**data)
    rights_obj.save()
    return JsonResponse().set_body("新增权限数据成功").ok()


@system_api.put("/rights")
@jwt_required()
def change_rights():
    data = request.get_json()
    rid = data["id"]
    del data["id"]

    rights_obj: RightsORM = RightsORM.query.get(rid)
    # for key, value in data.items():
    #     setattr(rights_obj, key, value)
    rights_obj.code = data.get("code")
    rights_obj.name = data.get("name")
    rights_obj.pid = data.get("pid")
    rights_obj.sort = data.get("sort")
    rights_obj.status = data.get("status")
    rights_obj.type = data.get("type")
    rights_obj.url = data.get("url")
    rights_obj.save()
    return JsonResponse().set_body("修改权限数据成功").ok()


@system_api.delete("/rights/<int:rid>")
@jwt_required()
def delete_rights(rid):
    rights_obj = RightsORM.query.get(rid)
    rights_obj.delete()
    return JsonResponse().set_body("删除权限数据成功").ok()


@system_api.get("/rights/tree")
def get_rights_tree():
    # 1. 获取所有的权限
    rights_all = db.session.execute(db.select(RightsORM)).scalars()
    rights_list = [
        {"id": r.id, "pid": r.pid, "label": r.name, "sort": r.sort} for r in rights_all
    ]
    # 2. 获取已有权限 id 集合
    # 3. 列表转属性组件
    rights_list.sort(key=lambda item: (item["pid"], item["id"]), reverse=True)
    tree_dict = {}
    for rights_dict in rights_list:  # 遍历子节点
        # 2. 如果当前阶段已经存在于树状表格字典，则是父节点
        if rights_dict["id"] in tree_dict.keys():
            # 将之前的节点添加到父节点之下
            rights_dict["children"] = deepcopy(tree_dict[rights_dict["id"]])
            rights_dict["children"].sort(key=lambda item: item["sort"])
            del tree_dict[rights_dict["id"]]

        # 1. 如果父节点未出现在树状字典里面，就新增子节点列表，否则就追加
        if rights_dict["pid"] not in tree_dict.keys():
            tree_dict[rights_dict["pid"]] = [rights_dict]
        else:
            tree_dict[rights_dict["pid"]].append(rights_dict)
    data = tree_dict.get(0)
    data.sort(key=lambda item: item["sort"])
    return JsonResponse().set_body(data).ok()


@system_api.put("/rights/status/<int:rid>")
@jwt_required()
def change_rights_status(rid):
    data = request.get_json() or {}
    rights_obj = RightsORM.query.get(rid)
    if rights_obj is None:
        return JsonResponse().set_msg("权限不存在").not_found()
    if "status" in data:
        rights_obj.status = bool(data.get("status"))
    rights_obj.save()
    return JsonResponse().set_msg("状态更新成功").ok()


@system_api.post("/rights/production")
@jwt_required(optional=True)
def production_rights():
    current_user = get_current_user()
    if current_user:
        data = current_user.json()
        data["role_name"] = [role.name for role in current_user.role_list]
        data["role_code"] = [role.code for role in current_user.role_list]
        data["permission_code"] = list(
            {
                permission.code
                for role in current_user.role_list
                for permission in role.rights_list
                if permission.code
            }
        )
        return JsonResponse().set_body(data).set_msg("获取个人数据成功").ok()
    else:
        return JsonResponse().set_msg("请先进行登录，然后再获取用户数据").ok()
