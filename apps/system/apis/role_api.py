from flask import request

from ...core.utils.responses import JsonResponse
from ..crud import RoleCrud
from ..extentions import db
from ..orms import RightsORM, RoleORM
from . import system_api


@system_api.get("/role")
def get_roles():
    req_args = request.args

    q = RoleCrud.get_query_q()

    if name := req_args.get("name"):
        q = q.where(RoleORM.name.like(f"%{name}%"))

    # q = q.order_by(RoleORM.create_time.desc())
    pages = RoleCrud.paginate(q)

    return JsonResponse().set_table(pages).ok()


@system_api.post("/role")
def post_role():
    data = request.json
    RoleORM.create(data)
    return JsonResponse().set_msg("创建角色成功").ok()


@system_api.put("/role")
def put_role():
    data = request.json
    role: RoleORM = RoleCrud.get_by_id(data.get("id"))
    role.update(data)
    return JsonResponse().set_msg("修改角色信息成功").ok()


@system_api.delete("/role/<_id>")
def delete_role(_id):
    role: RoleORM = RoleCrud.get_by_id(_id)
    role.delete()
    return JsonResponse().set_msg("删除角色成功").ok()


@system_api.get("/role/<_id>")
def get_user(_id):
    role = RoleCrud.get_by_id(_id)
    return JsonResponse().set_body(role.as_json()).ok()


@system_api.get("/role/tree_select")
def get_role_tree_select():
    role_list = RoleORM.query.all()
    ret = [{"label": role.name, "value": role.id} for role in role_list]
    return JsonResponse().set_body(ret).ok()


@system_api.get("/role/role_rights/<int:rid>")
def role_rights(rid):
    role: RoleORM = db.session.execute(
        db.select(RoleORM).where(RoleORM.id == rid)
    ).scalar()
    own_rights_list = []
    for r in role.rights_list.all():
        if r.type == "auth":
            own_rights_list.append(r.id)
        elif r.type == "path":
            if not r.children:
                own_rights_list.append(r.id)
    return JsonResponse().set_body(own_rights_list).set_msg("返回角色权限数据成功").ok()


@system_api.put("/role/role_rights/<int:rid>")
def change_role_rights(rid):
    permission_ids = request.get_json().get("rights_ids", "")

    role: RoleORM = db.session.execute(
        db.select(RoleORM).where(RoleORM.id == rid)
    ).scalar()
    rights_obj_list = db.session.execute(
        db.select(RightsORM).where(RightsORM.id.in_(permission_ids))
    ).all()
    role.rights_list = [r[0] for r in rights_obj_list]
    role.save()
    return JsonResponse().set_msg("授权成功").ok()
