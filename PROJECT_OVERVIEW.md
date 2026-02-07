# Simple Admin Flask - 项目说明

## 项目定位
这是一个基于 Flask + Layui 的后台管理系统示例，包含用户/角色/权限/部门等基础管理功能，并提供完整的前后端接口对接示例。

## 技术栈
- 后端：Flask、Flask-SQLAlchemy、Flask-JWT-Extended
- 前端：Layui
- 数据库：默认 SQLite（可切换 MySQL）

## 目录结构（关键部分）
- `app.py`：Flask 应用入口
- `configs.py`：环境配置（默认 `dev` 使用 SQLite）
- `apps/system/apis/`：系统管理 API（用户/角色/权限/部门/登录等）
- `apps/system/orms/`：ORM 模型
- `apps/system/extentions/init_script.py`：初始化数据脚本（CLI）
- `templates/admin/`：后台前端页面
- `static/js/`：前端业务脚本

## 主要功能
- 用户管理：列表/新增/编辑/删除、角色授权
- 角色管理：列表/新增/编辑/删除、权限授权
- 权限管理：列表/新增/编辑/删除、状态开关
- 部门管理：树状列表、状态开关
- 登录/注册/重置密码：真实接口对接

## 已对接的 API 端点
- 认证
  - `POST /api/v1/auth/login`
  - `POST /api/v1/auth/signup`
  - `POST /api/v1/auth/reset_password`
  - `GET  /api/v1/auth/sms_code`
- 用户
  - `GET  /api/v1/user`
  - `POST /api/v1/user`
  - `PUT  /api/v1/user`
  - `DELETE /api/v1/user/<id>`
  - `GET  /api/v1/user/user_role/<uid>`
  - `PUT  /api/v1/user/user_role/<uid>`
- 角色
  - `GET  /api/v1/role`
  - `POST /api/v1/role`
  - `PUT  /api/v1/role`
  - `DELETE /api/v1/role/<id>`
  - `GET  /api/v1/role/tree_select`
  - `GET  /api/v1/role/role_rights/<id>`
  - `PUT  /api/v1/role/role_rights/<id>`
- 权限
  - `GET  /api/v1/rights/treetable`
  - `POST /api/v1/rights`
  - `PUT  /api/v1/rights`
  - `DELETE /api/v1/rights/<id>`
  - `GET  /api/v1/rights/tree`
  - `PUT  /api/v1/rights/status/<id>`
- 部门
  - `GET  /api/v1/department`
  - `POST /api/v1/department`
  - `PUT  /api/v1/department`
  - `DELETE /api/v1/department/<id>`
  - `GET  /api/v1/department/tree_select`
  - `PUT  /api/v1/department/status/<id>`

## 前端交互说明
- 统一接口前缀：`/api/v1`
- 登录成功后将 `access_token` 存入 `localStorage`，后续请求带 `Authorization: Bearer <token>`
- Layui 表格请求参数映射：`page` + `size`
- 响应格式：`{code, msg, data, total, page, per_page}`

## 数据库初始化
- 执行：
  - `uv run flask --app app.py init`
- 行为：
  - `drop_all` + `create_all` + 写入初始化数据（权限/角色/部门/用户）

## 图标与字段清理说明
- 权限管理中的“图标”和“打开方式”已从前端/后端逻辑移除
- ORM 中的 `icon_sign`、`open_type` 字段已删除并重建数据库
- 用户“昵称”字段已从前端/后端逻辑移除

## 启动方式（开发）
1. 安装依赖：`uv sync`
2. 初始化数据库：`uv run flask --app app.py init`
3. 启动应用：`uv run python app.py`
4. 访问：`http://localhost:8001/admin/login.html`

## 常见注意事项
- 若切换 MySQL，请修改 `configs.py` 中 `SQLALCHEMY_DATABASE_URI`
- 每次 `init` 都会清空数据库并重建数据

