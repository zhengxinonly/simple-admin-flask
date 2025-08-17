from flask import Flask

# 权限数据
RIGHTS_DATA = [
    {
        "id": 100,
        "name": "系统管理",
        "code": "ums:rights",
        "type": "menu",
        "url": "/admin/system",
        "icon_sign": "material-symbols-light:brightness-5-outline-rounded",
        "status": 1,
        "sort": 2,
        "open_type": "",
        "pid": 0,
    },
    {
        "id": 101,
        "name": "权限管理",
        "code": "ums:rights:list",
        "type": "path",
        "url": "/admin/system/rights",
        "icon_sign": "material-symbols-light:person-search-outline-rounded",
        "status": 1,
        "sort": 3,
        "open_type": "",
        "pid": 100,
    },
    {
        "id": 102,
        "name": "新增权限",
        "code": "ums:rights:create",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 101,
    },
    {
        "id": 103,
        "name": "修改权限",
        "code": "ums:rights:update",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 101,
    },
    {
        "id": 104,
        "name": "获取权限",
        "code": "ums:rights:read",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 101,
    },
    {
        "id": 105,
        "name": "删除权限",
        "code": "ums:rights:delete",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 101,
    },
    {
        "id": 106,
        "name": "角色管理",
        "code": "ums:role",
        "type": "path",
        "url": "/admin/system/role",
        "icon_sign": "material-symbols-light:deployed-code-account-outline-sharp",
        "status": 1,
        "sort": 2,
        "open_type": "",
        "pid": 100,
    },
    {
        "id": 107,
        "name": "新增角色",
        "code": "ums:role:create",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 106,
    },
    {
        "id": 108,
        "name": "查询角色",
        "code": "ums:role:read",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 106,
    },
    {
        "id": 109,
        "name": "修改角色",
        "code": "ums:role:update",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 106,
    },
    {
        "id": 110,
        "name": "删除角色",
        "code": "ums:role:delete",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 106,
    },
    {
        "id": 111,
        "name": "部门管理",
        "code": "ums:department",
        "type": "path",
        "url": "/admin/system/department",
        "icon_sign": "material-symbols-light:school-outline-rounded",
        "status": 1,
        "sort": 4,
        "open_type": "",
        "pid": 100,
    },
    {
        "id": 112,
        "name": "新建部门",
        "code": "ums:department:create",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 111,
    },
    {
        "id": 113,
        "name": "修改部门",
        "code": "ums:department:update",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 111,
    },
    {
        "id": 114,
        "name": "删除部门",
        "code": "ums:department:delete",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 111,
    },
    {
        "id": 115,
        "name": "查询部门",
        "code": "ums:department:read",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 111,
    },
    {
        "id": 116,
        "name": "用户管理",
        "code": "ums:user",
        "type": "path",
        "url": "/admin/system/user",
        "icon_sign": "material-symbols-light:person-2-outline-rounded",
        "status": 1,
        "sort": 1,
        "open_type": "",
        "pid": 100,
    },
    {
        "id": 117,
        "name": "新增用户",
        "code": "ums:user:create",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 1,
        "open_type": "",
        "pid": 116,
    },
    {
        "id": 118,
        "name": "修改用户",
        "code": "ums:user:update",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 116,
    },
    {
        "id": 119,
        "name": "查询用户",
        "code": "ums:user:read",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 116,
    },
    {
        "id": 120,
        "name": "查询用户",
        "code": "ums:user:read",
        "type": "auth",
        "url": "",
        "icon_sign": "",
        "status": 1,
        "sort": 0,
        "open_type": "",
        "pid": 116,
    },
    {
        "id": 121,
        "name": "字典管理",
        "code": "ums:rights:dicts",
        "type": "path",
        "url": "/admin/system/dict",
        "icon_sign": "material-symbols-light:dictionary-outline-rounded",
        "status": 1,
        "sort": 5,
        "open_type": "",
        "pid": 100,
    },
]

# 角色数据
ROLE_DATA = [
    {
        "id": 1,
        "name": "超级管理员",
        "code": "super_admin",
        "desc": "",
        "rights_ids": "100:101:102:103:104:105:106:107:109:108:110:111:112:113:114:115:116:117:118:119:120:121",  # noqa: E501
    },
    {
        "id": 2,
        "name": "普通管理员",
        "code": "admin",
        "desc": "",
        "rights_ids": "106:107:109:108:110:111:112:113:114:115:116:117:118:119:120",
    },
    {
        "id": 3,
        "name": "普通用户",
        "code": "user",
        "desc": "",
        "rights_ids": "111:112:113:114:115:116:117:118:119:120",
    },
]

# 部门数据
DEPARTMENT_DATA = [
    {
        "id": 1,
        "name": "集团总部",
        "leader": "集团负责人",
        "enable": "",
        "pid": 0,
    },
    {
        "id": 2,
        "name": "济南分公司",
        "leader": "就眠仪式",
        "enable": "",
        "pid": 1,
    },
    {
        "id": 3,
        "name": "唐山分公司",
        "leader": "mkg",
        "enable": "",
        "pid": 1,
    },
    {
        "id": 4,
        "name": "济南分公司 - 开发部",
        "leader": "就眠仪式",
        "enable": "",
        "pid": 4,
    },
    {
        "id": 5,
        "name": "唐山分公司 - 测试部",
        "leader": "mkg",
        "enable": "",
        "pid": 5,
    },
    {
        "id": 6,
        "name": "长沙分公司",
        "leader": "正心全栈编程",
        "enable": "",
        "pid": 1,
    },
    {
        "id": 7,
        "name": "长沙分公司-VIP 服务中心",
        "leader": "正心全栈编程",
        "enable": "",
        "pid": 6,
    },
    {
        "id": 8,
        "name": "长沙分公司 - 招生中心",
        "leader": "正心全栈编程",
        "enable": "",
        "pid": 6,
    },
    {
        "id": 9,
        "name": "长沙分公司 - 运营中心",
        "leader": "正心全栈编程",
        "enable": "",
        "pid": 6,
    },
]

# 用户数据
USER_DATA = [
    {
        "id": 1,
        "nickname": "zhengxinonly",
        "username": "正心全栈编程",
        "password": "123456",
        "mobile": "18675867241",
        "email": "pyxxponly@gmail.com",
        "avatar": "",
        "department_id": 1,
        "role_ids": "1",
    },
    {
        "id": 2,
        "nickname": "admin",
        "username": "超级管理员",
        "password": "123456",
        "mobile": "15543526531",
        "email": "8540854@qq.com",
        "avatar": "",
        "department_id": 1,
        "role_ids": "2",
    },
]


def dict_to_orm(d, o):
    for k, v in d.items():
        if k == "password":
            o.password = v
        else:
            setattr(o, k, v or None)


def json_to_databases(data_list, orm):
    """将字典数据列表加载到数据库"""
    from apps.system.extentions import db

    for d in data_list:
        o = orm()
        dict_to_orm(d, o)
        db.session.add(o)
        db.session.flush()
    db.session.commit()


def register_script(app: Flask):
    @app.cli.command()
    def init():
        from apps.system.extentions import db
        from apps.system.orms import DepartmentORM, RightsORM, RoleORM, UserORM

        db.drop_all()
        db.create_all()

        # 加载权限数据
        json_to_databases(RIGHTS_DATA, RightsORM)

        # 加载角色数据
        json_to_databases(ROLE_DATA, RoleORM)

        # 设置角色权限关联
        for role_data in ROLE_DATA:
            role: RoleORM = RoleORM.query.get(role_data["id"])
            id_list = [int(_id) for _id in role_data["rights_ids"].split(":")]
            role.rights_list = RightsORM.query.filter(RightsORM.id.in_(id_list)).all()
            db.session.commit()

        # 加载部门数据
        json_to_databases(DEPARTMENT_DATA, DepartmentORM)

        # 加载用户数据
        json_to_databases(USER_DATA, UserORM)

        # 设置用户角色关联
        for user_data in USER_DATA:
            user: UserORM = UserORM.query.get(user_data["id"])
            id_list = [int(_id) for _id in user_data["role_ids"].split(":")]
            user.role_list = RoleORM.query.filter(RoleORM.id.in_(id_list)).all()
            db.session.commit()

    def test_sql():
        from apps.common.utils.responses import JsonResponse
        from apps.system.orms import UserORM
        from apps.system.repository import userRepo

        # exec text sql
        # rets = db.session.execute(
        #     sqa.text("select distinct p_code, p_name from cms_area order by p_code")
        # ).all()
        # print(dict(rets))
        # from apps.system.repository import userRepo
        #
        # user: UserORM = userRepo.find_user_by_phone("18273174909")
        # print(user)
        # print(user.role_list.all())
        # print(user.role_list)
        # print(user.username)
        # role_id = 1
        # role: RoleORM = roleRepo.get_by_id(role_id)
        # print(role)
        # print(role.permission_list)
        q = userRepo.get_query_q()
        q.order_by(UserORM.create_at.desc())

        class Page:
            page = 2
            per_page = 10

        pages = userRepo.paginate(q, page=Page())
        ret = []
        for item in pages.items:
            d = item.as_json()
            d["role_ids"] = [r.id for r in item.role_list.all()]
            ret.append(d)
        print(pages.items)
        print(pages.per_page)
        print(JsonResponse().set_table(pages).ok())
