from flask import request
from flask_jwt_extended import jwt_required

from apps.core.utils.page import Page
from apps.core.utils.responses import JsonResponse
from apps.system.services.user import UserService

from . import system_api_v2


@system_api_v2.get("/users")
@jwt_required()
def get_users():
    page = Page()
    phone = request.args.get("phone") or request.args.get("mobile")
    username = request.args.get("username")
    email = request.args.get("email")
    pages, data = UserService.list_users(
        phone=phone, username=username, email=email, page=page
    )
    return (
        JsonResponse()
        .set_table_info(pages)
        .set_body(data)
        .set_msg("查询用户数据成功")
        .ok()
    )


@system_api_v2.post("/users")
@jwt_required()
def create_user():
    data = request.get_json(silent=True) or {}
    user, error = UserService.create_user(data)
    if error:
        return JsonResponse().set_msg(error).failure()
    return (
        JsonResponse()
        .set_body(UserService.serialize_user(user))
        .set_msg("创建用户成功")
        .ok()
    )


@system_api_v2.put("/users")
@jwt_required()
def update_user():
    data = request.get_json(silent=True) or {}
    user_id = data.get("id")
    if not user_id:
        return JsonResponse().set_msg("缺少用户 ID").failure()
    user, error = UserService.update_user(user_id, data)
    if error == "用户不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    return (
        JsonResponse()
        .set_body(UserService.serialize_user(user))
        .set_msg("修改用户信息成功")
        .ok()
    )


@system_api_v2.delete("/users/<int:uid>")
@jwt_required()
def delete_user(uid: int):
    if not UserService.delete_user(uid):
        return JsonResponse().set_msg("用户不存在").not_found()
    return JsonResponse().set_msg("删除用户成功").ok()


@system_api_v2.get("/users/<int:uid>")
@jwt_required()
def get_user_detail(uid: int):
    user = UserService.find_by_id(uid)
    if not user:
        return JsonResponse().set_msg("用户不存在").not_found()
    return JsonResponse().set_body(UserService.serialize_user(user)).ok()


@system_api_v2.get("/users/<int:uid>/roles")
@jwt_required()
def get_user_role_ids(uid: int):
    role_ids = UserService.get_user_role_ids(uid)
    if role_ids is None:
        return JsonResponse().set_msg("用户不存在").not_found()
    return JsonResponse().set_body(role_ids).ok()


@system_api_v2.get("/users/tree-select")
@jwt_required()
def get_user_tree_options():
    department_id = request.args.get("department_id", default=0, type=int)
    data = UserService.get_user_tree_options(department_id=department_id)
    return JsonResponse().set_msg("获取树状数据成功").set_body(data).ok()
