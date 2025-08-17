from flask import request
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    get_current_user,
    jwt_required,
)

from apps.common.utils.responses import JsonResponse
from apps.system.repository import userRepo

from ..orms import UserORM
from . import system_api


@system_api.post("/auth/login")
def post_login():
    data = request.json
    user: UserORM = userRepo.find_user_by_mobile(data.get("mobile"))
    if not user:
        return JsonResponse().set_msg("手机号码不存在").failure()
    _flag = user.check_password(data.get("password"))
    if not _flag:
        return JsonResponse().set_msg("用户密码错误").failure()

    access_token = create_access_token(user)
    refresh_token = create_refresh_token(user)

    data = {
        "access_token": "Bearer " + access_token,
        "refresh_token": refresh_token,
    }
    user_data = user.as_json()
    user_data.pop("password_hash")
    data.update(user_data)

    data["role_name"] = [role.name for role in user.role_list]
    data["role_code"] = [role.code for role in user.role_list]
    data["role_rights"] = list(
        {
            rights.code
            for role in user.role_list
            for rights in role.rights_list
            if rights.code
        }
    )

    return JsonResponse().set_body(data).set_msg("用户登录成功").ok()


@system_api.post("/auth/signup")
def post_signup():
    data = request.json

    user: UserORM = userRepo.find_user_by_phone(data.get("phone"))
    if user:
        return JsonResponse().set_msg("用户已经存在").failure()

    # 密码加密
    data["password"] = userRepo.encrypt_password(data.get("password"))

    user: UserORM = UserORM.create(data)
    return user.as_json()


@system_api.post("/auth/repassword")
@system_api.post("/auth/re_password")
@jwt_required()
def re_password():
    data = request.json

    current_user: UserORM = get_current_user()

    _flag = current_user.check_password(data.get("old_password"))
    if not _flag:
        return JsonResponse().set_msg("旧密码错误").failure()

    current_user.password = data.get("new_password")
    current_user.save()
    return JsonResponse().set_msg("修改密码成功").ok()


@system_api.post("/auth/refresh")
def post_refresh():
    # TODO 刷新 token
    return {}
