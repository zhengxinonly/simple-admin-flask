from flask import request
from flask_jwt_extended import (
    create_access_token,
    get_current_user,
    jwt_required,
)

from apps.core.utils.responses import JsonResponse
from apps.system.models import UserORM
from apps.system.services.auth import AuthService

from . import system_api_v2


@system_api_v2.post("/auth/login")
def login():
    data = request.get_json(silent=True) or {}
    user = AuthService.authenticate_mobile(
        data.get("mobile", ""),
        data.get("password", ""),
    )
    if not user:
        return JsonResponse().set_msg("手机号码不存在或密码错误").failure()

    return (
        JsonResponse()
        .set_body(AuthService.login_payload(user))
        .set_msg("用户登录成功")
        .ok()
    )


@system_api_v2.post("/auth/signup")
def signup():
    data = request.get_json(silent=True) or {}
    mobile = data.get("mobile") or data.get("phone")
    password = data.get("password")

    if not mobile or not password:
        return JsonResponse().set_msg("缺少注册参数").failure()

    user = AuthService.authenticate_mobile(mobile, password)
    if user:
        return JsonResponse().set_msg("用户已经存在").failure()

    new_user = UserORM.create_without_save(
        {
            "username": data.get("username") or mobile,
            "mobile": mobile,
            "email": data.get("email"),
            "avatar": data.get("avatar"),
            "enable": (
                bool(data.get("enable")) if data.get("enable") is not None else True
            ),
        }
    )
    new_user.password = password
    new_user.save()

    return (
        JsonResponse()
        .set_body(AuthService.serialize_user(new_user))
        .set_msg("注册成功")
        .ok()
    )


@system_api_v2.post("/auth/oauth-login")
def oauth_login():
    mobile = request.form.get("username", "")
    password = request.form.get("password", "")
    user = AuthService.authenticate_mobile(mobile, password)
    if not user:
        return {"detail": "Incorrect username or password"}, 401
    return AuthService.oauth_login_payload(user), 200


@system_api_v2.get("/auth/me")
@jwt_required()
def get_me():
    current_user: UserORM = get_current_user()
    return AuthService.serialize_user(current_user), 200


@system_api_v2.post("/auth/change-password")
@jwt_required()
def change_password():
    data = request.get_json(silent=True) or {}
    current_user: UserORM = get_current_user()

    if not current_user.check_password(data.get("old_password", "")):
        return JsonResponse().set_msg("旧密码错误").failure()

    current_user.password = data.get("new_password", "")
    current_user.save()
    return JsonResponse().set_msg("修改密码成功").ok()


@system_api_v2.post("/auth/refresh")
@jwt_required(refresh=True)
def refresh_token():
    current_user: UserORM = get_current_user()
    access_token = create_access_token(current_user)
    return (
        JsonResponse()
        .set_body({"access_token": f"Bearer {access_token}"})
        .set_msg("刷新 Token 成功")
        .ok()
    )


@system_api_v2.get("/auth/menu")
@jwt_required()
def get_menu():
    current_user: UserORM = get_current_user()
    return JsonResponse().set_body(AuthService.build_menu_tree(current_user)).ok()
