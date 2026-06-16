# AGENT.md

## 项目定位

`simple-admin-flask` 是当前 Flask 版本的后台管理项目，包含 `/api/v1` 后端接口和 Layui 后台管理页面。当前说明以现有文件和接口为准。

本项目主打 Flask 和 Python 的动态开发方式，当前不引入 Pydantic/schema 层。接口参数在视图函数和 service 层内直接处理。

## 运行环境

- Python：`>=3.13`
- 包管理：`uv`
- Web 框架：`Flask`
- ORM：`Flask-SQLAlchemy`
- 认证：`Flask-JWT-Extended`
- 数据迁移扩展：`Flask-Migrate`
- 跨域：`Flask-Cors`
- 日志：`loguru`
- 默认启动端口：`8000`

常用命令：

```bash
uv sync
uv run flask --app app.py init
uv run python app.py
uv run ruff check .
uv run ruff format .
```

`init` 命令会执行 `drop_all + create_all + seed data`，只适合本地开发或演示环境。

## 应用入口

- `app.py` 调用 `apps.create_app()` 创建 Flask 应用。
- `apps/__init__.py` 读取 `DEVELOPMENT_MODE`，默认使用 `dev` 配置。
- `configs.py` 管理 `dev / test / prod` 配置。
- 开发环境默认数据库为 `sqlite:///simple_admin_flask.cache.db`。

## 当前目录职责

- `apps/core/bootstrap/`：扩展注册、CLI 初始化、日志注册。
- `apps/core/extensions/`：`db`、`migrate`、`jwt`、`cors`、`redis_store` 等扩展实例。
- `apps/core/utils/`：响应结构、分页、树构建、雪花 ID 等通用工具。
- `apps/system/api/`：当前 `/api/v1` 接口主目录。
- `apps/system/models/`：SQLAlchemy ORM 模型。
- `apps/system/repositories/`：数据访问封装。
- `apps/system/services/`：业务服务层。
- `apps/system/views/`：后台页面路由。
- `templates/admin/`：Layui 后台页面模板。
- `static/js/`：后台页面脚本。

## 后台页面

页面入口：

- `/admin/`
- `/admin/index.html`
- `/admin/dash.html`
- `/admin/login.html`
- `/admin/register.html`
- `/admin/reset_password.html`
- `/admin/system/<page>.html`

当前系统管理页面：

- `templates/admin/system/user.html`
- `templates/admin/system/role.html`
- `templates/admin/system/permissions.html`
- `templates/admin/system/department.html`

当前页面脚本：

- `static/js/admin.js`：公共接口地址、认证头、后台登录守卫、退出登录、头部用户名。
- `static/js/passport.js`：登录、注册、重置密码、测试验证码弹窗、记住手机号。
- `static/js/dash.js`：后台首页概览。
- `static/js/user.js`：用户管理。
- `static/js/role.js`：角色管理。
- `static/js/permissions.js`：权限管理。
- `static/js/department.js`：部门管理。

登录态存放在 `localStorage`：

- `access_token`
- `refresh_token`
- `remember_mobile`

## 接口前缀

所有主接口挂载在：

```text
/api/v1
```

响应结构使用 `apps/core/utils/responses.py` 的 `JsonResponse`：

```json
{
  "code": 200000,
  "msg": "成功",
  "data": {}
}
```

分页响应会额外包含：

```json
{
  "total": 0,
  "page": 1,
  "per_page": 10
}
```

## 当前接口

后台首页：

- `GET /api/v1/dashboard/overview`

认证：

- `POST /api/v1/auth/login`
- `POST /api/v1/auth/signup`
- `POST /api/v1/auth/oauth-login`
- `GET /api/v1/auth/me`
- `POST /api/v1/auth/change-password`
- `POST /api/v1/auth/refresh`
- `GET /api/v1/auth/menu`

用户：

- `GET /api/v1/users`
- `POST /api/v1/users`
- `PUT /api/v1/users`
- `DELETE /api/v1/users/<uid>`
- `GET /api/v1/users/<uid>`
- `GET /api/v1/users/<uid>/roles`
- `GET /api/v1/users/tree-select`

角色：

- `GET /api/v1/roles`
- `GET /api/v1/roles/tree-select`
- `GET /api/v1/roles/<rid>`
- `GET /api/v1/roles/<rid>/permissions`
- `POST /api/v1/roles`
- `PUT /api/v1/roles`
- `DELETE /api/v1/roles/<rid>`
- `PUT /api/v1/roles/<rid>/permissions`

权限：

- `GET /api/v1/permissions`
- `GET /api/v1/permissions/tree-table`
- `GET /api/v1/permissions/tree`
- `POST /api/v1/permissions`
- `PUT /api/v1/permissions`
- `DELETE /api/v1/permissions/<permission_id>`
- `POST /api/v1/permissions/batch-delete`
- `POST /api/v1/permissions/overview`

部门：

- `GET /api/v1/departments`
- `GET /api/v1/departments/tree-select`
- `POST /api/v1/departments`
- `PUT /api/v1/departments`
- `DELETE /api/v1/departments/<rid>`
- `DELETE /api/v1/departments/batch-delete`

字典：

- `GET /api/v1/dicts`
- `GET /api/v1/dicts/search`
- `POST /api/v1/dicts`
- `PUT /api/v1/dicts`
- `DELETE /api/v1/dicts/<rid>`
- `DELETE /api/v1/dicts/batch-delete`

地区：

- `GET /api/v1/areas/provinces`
- `GET /api/v1/areas/cities`
- `GET /api/v1/areas/districts`

上传：

- `POST /api/v1/uploads/order-images`
- `DELETE /api/v1/uploads/order-images`

## 命名约定

当前统一使用：

- `permissions`
- `permission_ids`
- `permission_codes`
- `departments`
- `tree-select`
- `change-password`

## 初始化数据

初始化数据在 `apps/core/bootstrap/cli.py`。

默认用户：

- `18675867241 / 123456`

默认部门：

- `集团总部`
- `长沙分公司`

权限码以 `ums:*` 为主，例如：

- `ums:system`
- `ums:users`
- `ums:roles`
- `ums:permissions`
- `ums:departments`
- `ums:permissions:dicts`

## 开发注意事项

- 新增代码应放在当前目录职责范围内。
- 系统资源接口继续使用复数 REST 风格。
- Layui 页面表格使用 `tableParseData()` 转换 `JsonResponse` 分页响应。
- 需要鉴权的请求使用 `getAuthHeaders()` 附带 `Authorization`。
- 删除 ORM 记录时会写入 `RecycleORM`，逻辑在 `BaseORM.delete()`。
- 当前后台验证码是测试实现，通过弹窗返回验证码；真实项目需要对接短信服务。
- 当前 README 面向普通用户，只保留运行和访问说明；技术上下文维护在本文件。
