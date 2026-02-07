from flask import request
from flask_sqlalchemy.pagination import Pagination

from apps.core.utils.responses import JsonResponse
from apps.system.extentions import db
from apps.system.orms import DepartmentORM

from . import system_api


@system_api.get("/department")
def department_list():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("size", default=10, type=int)

    q = db.select(DepartmentORM)
    q = q.where(DepartmentORM.pid == 0)
    pages: Pagination = db.paginate(q, page=page, per_page=per_page)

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


@system_api.post("/department")
def create_department():
    data = request.get_json()
    department = DepartmentORM(**data)
    department.save()
    return JsonResponse().set_msg("新增部门成功").ok()


@system_api.put("/department")
def change_department():
    data = request.get_json()
    rid = data["id"]
    data.pop("update_at", None)
    data.pop("id", None)

    department_obj = DepartmentORM.query.get(rid)
    for key, value in data.items():
        setattr(department_obj, key, value)
    department_obj.save()
    return JsonResponse().set_msg("修改部门成功").ok()


@system_api.delete("/department/<int:rid>")
def del_department(rid):
    department_obj = DepartmentORM.query.get(rid)
    department_obj.delete()
    return JsonResponse().set_msg("删除删除成功").ok()


@system_api.get("/department/tree_select")
def get_department_tree():
    ret = []

    q = db.select(DepartmentORM)
    q = q.where(DepartmentORM.pid == 0)
    items = db.session.execute(q).scalars()
    for item in items:
        data = {"value": item.id, "label": item.name, "children": []}
        if item.children:
            data["isParent"] = True
        for child in item.children:
            child_data = {"value": child.id, "label": child.name, "children": []}
            if child.children:
                child_data["isParent"] = True
            for son in child.children:
                son_data = {"value": son.id, "label": son.name}
                child_data["children"].append(son_data)
            data["children"].append(child_data)
        ret.append(data)
    return JsonResponse().set_body(ret).ok()


@system_api.put("/department/status/<int:rid>")
def change_department_status(rid):
    data = request.get_json() or {}
    department_obj = DepartmentORM.query.get(rid)
    if department_obj is None:
        return JsonResponse().set_msg("部门不存在").not_found()
    if "enable" in data:
        department_obj.enable = bool(data.get("enable"))
    department_obj.save()
    return JsonResponse().set_msg("状态更新成功").ok()
