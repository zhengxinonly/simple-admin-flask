from flask_jwt_extended import get_current_user, jwt_required
from sqlalchemy import func

from apps.core.extensions import db
from apps.core.utils.responses import JsonResponse
from apps.system.models import DepartmentORM, PermissionORM, RoleORM, UserORM
from apps.system.services.auth import AuthService

from . import system_api_v2


@system_api_v2.get("/dashboard/overview")
@jwt_required()
def get_dashboard_overview():
    current_user: UserORM | None = get_current_user()
    if not current_user:
        return JsonResponse().set_msg("请先进行登录，然后再获取用户数据").ok()

    user_total = db.session.execute(
        db.select(func.count()).select_from(UserORM)
    ).scalar_one()
    role_total = db.session.execute(
        db.select(func.count()).select_from(RoleORM)
    ).scalar_one()
    department_total = db.session.execute(
        db.select(func.count()).select_from(DepartmentORM)
    ).scalar_one()
    permission_total = db.session.execute(
        db.select(func.count()).select_from(PermissionORM)
    ).scalar_one()
    enabled_permission_total = db.session.execute(
        db.select(func.count())
        .select_from(PermissionORM)
        .where(PermissionORM.status.is_(True))
    ).scalar_one()
    menu_total = db.session.execute(
        db.select(func.count())
        .select_from(PermissionORM)
        .where(PermissionORM.type == "menu")
    ).scalar_one()
    route_total = db.session.execute(
        db.select(func.count())
        .select_from(PermissionORM)
        .where(PermissionORM.type == "path")
    ).scalar_one()
    auth_total = db.session.execute(
        db.select(func.count())
        .select_from(PermissionORM)
        .where(PermissionORM.type == "auth")
    ).scalar_one()

    return (
        JsonResponse()
        .set_body(
            {
                "current_user": AuthService.serialize_user(current_user),
                "stats": {
                    "user_total": user_total,
                    "role_total": role_total,
                    "department_total": department_total,
                    "permission_total": permission_total,
                    "enabled_permission_total": enabled_permission_total,
                    "menu_total": menu_total,
                    "route_total": route_total,
                    "auth_total": auth_total,
                },
            }
        )
        .set_msg("获取后台概览成功")
        .ok()
    )
