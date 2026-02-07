from flask import request

from apps.system.extentions import db

from ...core.utils.responses import JsonResponse
from ..crud import UserCrud
from ..orms import DepartmentORM, RoleORM, UserORM
from . import system_api


@system_api.get("/user")
def get_users():
    req_args = request.args

    q = UserCrud.get_query_q()

    phone = req_args.get("phone") or req_args.get("mobile")
    if phone:
        q = q.where(UserORM.mobile.like(f"%{phone}%"))
    if school_id := req_args.get("school_id"):
        q = q.where(UserORM.school_id == school_id)
    if username := req_args.get("username"):
        q = q.where(UserORM.username.like(f"%{username}%"))

    q = q.order_by(UserORM.create_at.desc())
    pages = UserCrud.paginate(q)
    ret = []
    for item in pages.items:
        d = item.as_json()
        d["role_ids"] = [r.id for r in item.role_list.all()]
        d["department_ids"] = [r.id for r in item.department_list.all()]
        ret.append(d)
    return (
        JsonResponse()
        .set_table_info(pages)
        .set_body(ret)
        .set_msg("查询用户数据成功")
        .ok()
    )


@system_api.post("/user")
def post_user():
    data = request.json
    user: UserORM = UserCrud.find_user_by_mobile(data.get("mobile"))
    if user:
        return JsonResponse().set_msg("用户已经存在").failure()
    if not data.get("password_hash"):
        return JsonResponse().set_msg("请输入密码").failure()
    password_hash = data.get("password_hash")
    del data["password_hash"]

    user = UserORM()
    for key, value in data.items():
        setattr(user, key, value)
    user.password = password_hash
    user.save()
    return JsonResponse().set_msg("创建用户成功").ok()


@system_api.put("/user")
def put_user():
    data = request.json

    user: UserORM = UserCrud.get_by_id(data.get("id"))

    password_hash = data.pop("password_hash", None)
    if password_hash:
        if len(password_hash) < 20:
            user.password = password_hash

    role_ids = data.get("role_ids")
    if role_ids is not None:
        q = db.select(RoleORM)
        q = q.where(RoleORM.id.in_(role_ids))
        ret = db.session.execute(q).scalars()
        user.role_list = ret

    department_ids = data.get("department_ids")
    if department_ids is not None:
        q = db.select(DepartmentORM)
        q = q.where(DepartmentORM.id.in_(department_ids))
        depts = db.session.execute(q).scalars()
        user.department_list = depts
    user.update(data)
    return JsonResponse().set_msg("修改用户信息成功").ok()


@system_api.delete("/user/<_id>")
def delete_user(_id):
    user: UserORM = UserCrud.get_by_id(_id)
    user.delete()
    return JsonResponse().set_msg("删除用户成功").ok()


@system_api.get("/user/<_id>")
def get_role(_id):
    user = UserCrud.get_by_id(_id)
    return JsonResponse().set_body(user.as_json()).ok()


@system_api.get("/user/user_role/<int:uid>")
def get_user_role(uid):
    user: UserORM = db.session.execute(
        db.select(UserORM).where(UserORM.id == uid)
    ).scalar()

    wn_role_list = [r.id for r in user.role_list]
    return JsonResponse().set_body(wn_role_list).ok()


@system_api.put("/user/user_role/<int:uid>")
def change_user_role(uid):
    role_ids = request.get_json().get("role_ids", [])
    user: UserORM = db.session.execute(
        db.select(UserORM).where(UserORM.id == uid)
    ).scalar()
    q = db.select(RoleORM)
    q = q.where(RoleORM.id.in_(role_ids))
    ret = db.session.execute(q).scalars()
    user.role_list = ret
    user.save()
    return JsonResponse().set_msg("授权成功").ok()


@system_api.get("/user/tree_select")
def get_materials_out_employee_dropdown():
    """出库人员下拉选项"""
    department_id = request.args.get("department_id", 0)

    if department_id:
        dept = DepartmentORM.query.get(department_id)
        # print(dept)
        data_list = dept.user_list
    else:
        q = db.select(UserORM)
        data_list = db.session.execute(q).scalars()
    ret = []
    for data in data_list:
        if not data.is_disable:
            ret.append({"label": data.username, "value": data.id})

    return JsonResponse().set_msg("获取树状数据成功").set_body(ret).ok()
