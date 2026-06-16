from flask import request
from flask_jwt_extended import get_current_user, jwt_required

from apps.core.utils.responses import JsonResponse
from apps.system.models import UserORM
from apps.system.services.auth import AuthService
from apps.system.services.permission import PermissionService

from . import system_api_v2


@system_api_v2.get("/permissions")
@system_api_v2.get("/permissions/tree-table")
@jwt_required()
def get_permission_tree_table():
    page = request.args.get("page", type=int, default=1)
    size = request.args.get("size", type=int)
    per_page = request.args.get("per_page", type=int)
    page_size = per_page or size or 10
    name = request.args.get("name")
    code = request.args.get("code")
    pages, data = PermissionService.list_permission_tree_table(
        page=page,
        per_page=page_size,
        name=name,
        code=code,
    )
    return JsonResponse().set_table_info(pages).set_body(data).ok()


@system_api_v2.get("/permissions/tree")
@jwt_required()
def get_permission_tree():
    return JsonResponse().set_body(PermissionService.get_tree()).ok()


@system_api_v2.post("/permissions")
@jwt_required()
def create_permission():
    data = request.get_json(silent=True) or {}
    permission, error = PermissionService.create_permission(data)
    if error:
        return JsonResponse().set_msg(error).failure()
    return JsonResponse().set_msg("权限创建成功").set_body({"id": permission.id}).ok()


@system_api_v2.put("/permissions")
@jwt_required()
def update_permission():
    data = request.get_json(silent=True) or {}
    permission_id = data.get("id")
    if not permission_id:
        return JsonResponse().set_msg("缺少权限 ID").failure()
    permission, error = PermissionService.update_permission(permission_id, data)
    if error == "权限不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    return JsonResponse().set_msg("权限更新成功").set_body({"id": permission.id}).ok()


@system_api_v2.delete("/permissions/<int:permission_id>")
@jwt_required()
def delete_permission(permission_id: int):
    ok, error = PermissionService.delete_permission(permission_id)
    if error == "权限不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    if not ok:
        return JsonResponse().set_msg("权限删除失败").failure()
    return JsonResponse().set_msg("权限删除成功").ok()


@system_api_v2.post("/permissions/batch-delete")
@jwt_required()
def batch_delete_permissions():
    data = request.get_json(silent=True) or {}
    ids = data.get("ids", [])
    ok, error = PermissionService.batch_delete_permissions(ids)
    if error:
        return JsonResponse().set_msg(error).failure()
    if not ok:
        return JsonResponse().set_msg("权限批量删除失败").failure()
    return JsonResponse().set_msg("权限批量删除成功").ok()


@system_api_v2.post("/permissions/overview")
@jwt_required(optional=True)
def get_permission_overview():
    current_user: UserORM | None = get_current_user()
    if not current_user:
        return JsonResponse().set_msg("请先进行登录，然后再获取用户数据").ok()
    return (
        JsonResponse()
        .set_body(AuthService.serialize_user(current_user))
        .set_msg("获取个人数据成功")
        .ok()
    )
