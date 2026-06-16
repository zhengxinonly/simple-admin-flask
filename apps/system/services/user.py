from apps.core.extensions import db
from apps.system.models import DepartmentORM, RoleORM, UserORM
from apps.system.repositories import UserRepository


class UserService:
    @staticmethod
    def serialize_user(user: UserORM) -> dict:
        user_data = user.as_json()
        user_data.pop("password_hash", None)
        user_data["role_ids"] = [role.id for role in user.role_list]
        user_data["department_ids"] = [dept.id for dept in user.department_list]
        return user_data

    @staticmethod
    def find_by_id(user_id: int) -> UserORM | None:
        return UserRepository.get_by_id(user_id)

    @staticmethod
    def find_by_mobile(mobile: str) -> UserORM | None:
        return UserRepository.find_user_by_mobile(mobile)

    @staticmethod
    def find_by_username(username: str) -> UserORM | None:
        return UserORM.query.filter(UserORM.username == username).one_or_none()

    @classmethod
    def list_users(
        cls,
        phone: str | None = None,
        username: str | None = None,
        email: str | None = None,
        page=None,
    ):
        q = UserRepository.get_query_q()
        if phone:
            q = q.where(UserORM.mobile.like(f"%{phone}%"))
        if username:
            q = q.where(UserORM.username.like(f"%{username}%"))
        if email:
            q = q.where(UserORM.email.like(f"%{email}%"))
        q = q.order_by(UserORM.create_at.desc())
        pages = UserRepository.paginate(q, page=page)
        data = [cls.serialize_user(item) for item in pages.items]
        return pages, data

    @classmethod
    def create_user(cls, data: dict) -> tuple[UserORM | None, str | None]:
        mobile = data.get("mobile") or data.get("phone")
        password = data.get("password")
        username = data.get("username") or mobile

        if not mobile or not password:
            return None, "缺少创建用户参数"
        if cls.find_by_mobile(mobile):
            return None, "手机号已存在"
        if username and cls.find_by_username(username):
            return None, "用户名已存在"

        user = UserORM()
        user.username = username
        user.mobile = mobile
        user.email = data.get("email")
        user.avatar = data.get("avatar")
        user.enable = (
            bool(data.get("enable")) if data.get("enable") is not None else True
        )
        user.password = password

        role_ids = data.get("role_ids") or []
        if role_ids:
            q = db.select(RoleORM).where(RoleORM.id.in_(role_ids))
            user.role_list = db.session.execute(q).scalars()

        department_ids = data.get("department_ids") or []
        if department_ids:
            q = db.select(DepartmentORM).where(DepartmentORM.id.in_(department_ids))
            user.department_list = db.session.execute(q).scalars()

        user.save()
        return user, None

    @classmethod
    def update_user(cls, user_id: int, data: dict) -> tuple[UserORM | None, str | None]:
        user = cls.find_by_id(user_id)
        if not user:
            return None, "用户不存在"

        mobile = data.get("mobile")
        username = data.get("username")
        password = data.get("password")

        if mobile and mobile != user.mobile and cls.find_by_mobile(mobile):
            return None, "手机号已存在"
        if username and username != user.username and cls.find_by_username(username):
            return None, "用户名已存在"

        if password:
            user.password = password

        role_ids = data.get("role_ids")
        if role_ids is not None:
            q = db.select(RoleORM).where(RoleORM.id.in_(role_ids))
            user.role_list = db.session.execute(q).scalars()

        department_ids = data.get("department_ids")
        if department_ids is not None:
            q = db.select(DepartmentORM).where(DepartmentORM.id.in_(department_ids))
            user.department_list = db.session.execute(q).scalars()

        update_data = data.copy()
        update_data.pop("password", None)
        update_data.pop("phone", None)
        update_data.pop("role_ids", None)
        update_data.pop("department_ids", None)
        user.update(update_data)
        return user, None

    @classmethod
    def delete_user(cls, user_id: int) -> bool:
        user = cls.find_by_id(user_id)
        if not user:
            return False
        user.delete()
        return True

    @classmethod
    def get_user_role_ids(cls, user_id: int) -> list[int] | None:
        user = cls.find_by_id(user_id)
        if not user:
            return None
        return [role.id for role in user.role_list]

    @staticmethod
    def get_user_tree_options(department_id: int | None = 0) -> list[dict]:
        if department_id:
            dept = DepartmentORM.query.get(department_id)
            if not dept:
                return []
            data_list = dept.user_list
        else:
            q = db.select(UserORM)
            data_list = db.session.execute(q).scalars()

        return [
            {"label": user.username, "value": user.id}
            for user in data_list
            if user.enable
        ]
