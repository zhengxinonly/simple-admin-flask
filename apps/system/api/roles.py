from flask import request
from flask_jwt_extended import jwt_required

from apps.core.utils.page import Page
from apps.core.utils.responses import JsonResponse
from apps.system.services.role import RoleService

from . import system_api_v2


@system_api_v2.get("/roles")
@jwt_required()
def get_roles():
    page = Page()
    name = request.args.get("name")
    code = request.args.get("code")
    pages, data = RoleService.list_roles(name=name, code=code, page=page)
    return JsonResponse().set_table_info(pages).set_body(data).ok()


@system_api_v2.get("/roles/tree-select")
@jwt_required()
def get_role_tree_options():
    return JsonResponse().set_body(RoleService.get_role_tree_options()).ok()


@system_api_v2.get("/roles/<int:rid>")
@jwt_required()
def get_role(rid: int):
    role = RoleService.find_by_id(rid)
    if not role:
        return JsonResponse().set_msg("角色不存在").not_found()
    return JsonResponse().set_body(RoleService.serialize_role(role)).ok()


@system_api_v2.get("/roles/<int:rid>/permissions")
@jwt_required()
def get_role_permission_ids(rid: int):
    permission_ids = RoleService.get_role_permission_ids(rid)
    if permission_ids is None:
        return JsonResponse().set_msg("角色不存在").not_found()
    return JsonResponse().set_body(permission_ids).set_msg("返回角色权限数据成功").ok()


@system_api_v2.post("/roles")
@jwt_required()
def create_role():
    data = request.get_json(silent=True) or {}
    role, error = RoleService.create_role(data)
    if error:
        return JsonResponse().set_msg(error).failure()
    return (
        JsonResponse()
        .set_body(RoleService.serialize_role(role))
        .set_msg("创建角色成功")
        .ok()
    )


@system_api_v2.put("/roles")
@jwt_required()
def update_role():
    data = request.get_json(silent=True) or {}
    role_id = data.get("id")
    if not role_id:
        return JsonResponse().set_msg("缺少角色 ID").failure()
    role, error = RoleService.update_role(role_id, data)
    if error == "角色不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    return (
        JsonResponse()
        .set_body(RoleService.serialize_role(role))
        .set_msg("修改角色信息成功")
        .ok()
    )


@system_api_v2.delete("/roles/<int:rid>")
@jwt_required()
def delete_role(rid: int):
    ok, error = RoleService.delete_role(rid)
    if error == "角色不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    if not ok:
        return JsonResponse().set_msg("删除角色失败").failure()
    return JsonResponse().set_msg("删除角色成功").ok()


@system_api_v2.put("/roles/<int:rid>/permissions")
@jwt_required()
def update_role_permissions(rid: int):
    data = request.get_json(silent=True) or {}
    permission_ids = data.get("permission_ids", [])
    ok, error = RoleService.assign_permissions(rid, permission_ids)
    if error == "角色不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    if not ok:
        return JsonResponse().set_msg("授权失败").failure()
    return JsonResponse().set_msg("授权成功").ok()
