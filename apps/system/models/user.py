from datetime import datetime

import sqlalchemy as sqa
from sqlalchemy.orm import backref, relationship
from werkzeug.security import check_password_hash, generate_password_hash

from apps.core.extensions.db import BaseORM
from apps.core.utils import snowflake


class UserORM(BaseORM):
    __tablename__ = "ums_user"

    id = sqa.Column(
        sqa.Integer,
        primary_key=True,
        default=snowflake.generate,
        comment="自增 id",
    )
    username = sqa.Column(sqa.String(128), nullable=False, comment="登录名")
    password_hash = sqa.Column(sqa.String(255), nullable=False, comment="登录密码")
    mobile = sqa.Column(sqa.String(32), nullable=False, comment="手机")
    email = sqa.Column(sqa.String(64), comment="邮箱")
    avatar = sqa.Column(sqa.Text, comment="头像地址")

    enable = sqa.Column(sqa.Boolean, default=False, comment="是否启用")
    create_at = sqa.Column(
        sqa.DateTime, nullable=False, comment="创建时间", default=datetime.now
    )

    department_list = relationship(
        "DepartmentORM",
        secondary="ums_user_department",
        backref=backref("user_list"),
        lazy="dynamic",
    )
    role_list = relationship(
        "RoleORM", secondary="ums_user_role", backref=backref("user"), lazy="dynamic"
    )

    @property
    def password(self):
        return self.password_hash

    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password=password)

    def get_role_info(self):
        """获取用户角色和权限信息"""
        return {
            "role_names": [role.name for role in self.role_list],
            "role_codes": [role.code for role in self.role_list],
            "permission_codes": list(
                {
                    permission.code
                    for role in self.role_list
                    for permission in role.permissions
                    if permission.code
                }
            ),
        }
