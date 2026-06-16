from flask import Flask

# 权限数据
PERMISSION_DATA = [
    {
        "id": 100,
        "name": "系统管理",
        "code": "ums:system",
        "type": "menu",
        "url": "/system",
        "status": 1,
        "sort": 2,
        "pid": 0,
    },
    {
        "id": 101,
        "name": "权限管理",
        "code": "ums:permissions",
        "type": "path",
        "url": "/system/permissions",
        "status": 1,
        "sort": 3,
        "pid": 100,
    },
    {
        "id": 102,
        "name": "新增权限",
        "code": "ums:permissions:create",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 101,
    },
    {
        "id": 103,
        "name": "修改权限",
        "code": "ums:permissions:update",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 101,
    },
    {
        "id": 104,
        "name": "获取权限",
        "code": "ums:permissions:read",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 101,
    },
    {
        "id": 105,
        "name": "删除权限",
        "code": "ums:permissions:delete",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 101,
    },
    {
        "id": 106,
        "name": "角色管理",
        "code": "ums:roles",
        "type": "path",
        "url": "/system/role",
        "status": 1,
        "sort": 2,
        "pid": 100,
    },
    {
        "id": 107,
        "name": "新增角色",
        "code": "ums:roles:create",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 106,
    },
    {
        "id": 108,
        "name": "查询角色",
        "code": "ums:roles:read",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 106,
    },
    {
        "id": 109,
        "name": "修改角色",
        "code": "ums:roles:update",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 106,
    },
    {
        "id": 110,
        "name": "删除角色",
        "code": "ums:roles:delete",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 106,
    },
    {
        "id": 111,
        "name": "部门管理",
        "code": "ums:departments",
        "type": "path",
        "url": "/system/departments",
        "status": 1,
        "sort": 4,
        "pid": 100,
    },
    {
        "id": 112,
        "name": "新建部门",
        "code": "ums:departments:create",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 111,
    },
    {
        "id": 113,
        "name": "修改部门",
        "code": "ums:departments:update",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 111,
    },
    {
        "id": 114,
        "name": "删除部门",
        "code": "ums:departments:delete",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 111,
    },
    {
        "id": 115,
        "name": "查询部门",
        "code": "ums:departments:read",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 111,
    },
    {
        "id": 116,
        "name": "用户管理",
        "code": "ums:users",
        "type": "path",
        "url": "/system/user",
        "status": 1,
        "sort": 1,
        "pid": 100,
    },
    {
        "id": 117,
        "name": "新增用户",
        "code": "ums:users:create",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 1,
        "pid": 116,
    },
    {
        "id": 118,
        "name": "修改用户",
        "code": "ums:users:update",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 116,
    },
    {
        "id": 119,
        "name": "查询用户",
        "code": "ums:users:read",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 116,
    },
    {
        "id": 120,
        "name": "删除用户",
        "code": "ums:users:delete",
        "type": "auth",
        "url": "",
        "status": 1,
        "sort": 0,
        "pid": 116,
    },
    {
        "id": 121,
        "name": "字典管理",
        "code": "ums:permissions:dicts",
        "type": "path",
        "url": "/system/dicts",
        "status": 1,
        "sort": 5,
        "pid": 100,
    },
]

ROLE_DATA = [
    {
        "id": 1,
        "name": "超级管理员",
        "code": "super_admin",
        "desc": "",
        "permission_ids": (
            "100:101:102:103:104:105:106:107:109:108:110:"
            "111:112:113:114:115:116:117:118:119:120:121"
        ),
    },
    {
        "id": 2,
        "name": "普通管理员",
        "code": "admin",
        "desc": "",
        "permission_ids": "106:107:109:108:110:111:112:113:114:115:116:117:118:119:120",
    },
    {
        "id": 3,
        "name": "普通用户",
        "code": "user",
        "desc": "",
        "permission_ids": "111:112:113:114:115:116:117:118:119:120",
    },
]

DEPARTMENT_DATA = [
    {"id": 1, "name": "集团总部", "leader": "集团负责人", "enable": True, "pid": 0},
    {"id": 2, "name": "长沙分公司", "leader": "正心全栈编程", "enable": True, "pid": 1},
]

USER_DATA = [
    {
        "id": 1,
        "username": "正心全栈编程",
        "password": "123456",
        "mobile": "18675867241",
        "email": "pyxxponly@gmail.com",
        "avatar": "",
        "department_ids": [1],
        "role_ids": [1],
    },
]


def parse_ids(value):
    if not value:
        return []
    if isinstance(value, str):
        return [int(_id) for _id in value.split(":") if _id]
    return [int(_id) for _id in value]


def dict_to_orm(data, orm_obj):
    for key, value in data.items():
        if key in {"role_ids", "department_ids"}:
            continue
        if key == "status":
            setattr(orm_obj, key, bool(value))
        elif key == "enable":
            setattr(orm_obj, key, bool(value))
        elif key == "password":
            orm_obj.password = value
        else:
            setattr(orm_obj, key, None if value == "" else value)


def json_to_databases(data_list, orm):
    from apps.core.extensions import db

    for data in data_list:
        orm_obj = orm()
        dict_to_orm(data, orm_obj)
        db.session.add(orm_obj)
        db.session.flush()
    db.session.commit()


def register_cli_commands(app: Flask):
    @app.cli.command()
    def init():
        from apps.core.extensions import db
        from apps.system.models import DepartmentORM, PermissionORM, RoleORM, UserORM

        db.drop_all()
        db.create_all()

        json_to_databases(PERMISSION_DATA, PermissionORM)
        json_to_databases(ROLE_DATA, RoleORM)

        for role_data in ROLE_DATA:
            role: RoleORM = RoleORM.query.get(role_data["id"])
            id_list = [int(_id) for _id in role_data["permission_ids"].split(":")]
            role.permissions = PermissionORM.query.filter(
                PermissionORM.id.in_(id_list)
            ).all()
            db.session.commit()

        json_to_databases(DEPARTMENT_DATA, DepartmentORM)
        json_to_databases(USER_DATA, UserORM)

        for user_data in USER_DATA:
            user: UserORM = UserORM.query.get(user_data["id"])
            id_list = parse_ids(user_data["role_ids"])
            user.role_list = RoleORM.query.filter(RoleORM.id.in_(id_list)).all()
            department_ids = parse_ids(user_data.get("department_ids"))
            if department_ids:
                q = db.select(DepartmentORM).where(DepartmentORM.id.in_(department_ids))
                user.department_list = db.session.execute(q).scalars().all()
            db.session.commit()
