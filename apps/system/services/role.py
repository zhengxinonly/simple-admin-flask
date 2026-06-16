from apps.core.extensions import db
from apps.system.models import PermissionORM, RoleORM, UserORM
from apps.system.repositories import RoleRepository


class RoleService:
    @staticmethod
    def serialize_role(role: RoleORM) -> dict:
        role_data = role.as_json()
        role_data["permission_ids"] = [permission.id for permission in role.permissions]
        return role_data

    @staticmethod
    def find_by_id(role_id: int) -> RoleORM | None:
        return RoleRepository.get_by_id(role_id)

    @staticmethod
    def find_by_name(name: str) -> RoleORM | None:
        return RoleORM.query.filter(RoleORM.name == name).one_or_none()

    @staticmethod
    def find_by_code(code: str) -> RoleORM | None:
        return RoleORM.query.filter(RoleORM.code == code).one_or_none()

    @classmethod
    def list_roles(
        cls,
        name: str | None = None,
        code: str | None = None,
        page=None,
    ):
        q = RoleRepository.get_query_q()
        if name:
            q = q.where(RoleORM.name.like(f"%{name}%"))
        if code:
            q = q.where(RoleORM.code.like(f"%{code}%"))
        pages = RoleRepository.paginate(q, page=page)
        data = [cls.serialize_role(item) for item in pages.items]
        return pages, data

    @classmethod
    def create_role(cls, data: dict) -> tuple[RoleORM | None, str | None]:
        name = data.get("name")
        code = data.get("code")
        if not name or not code:
            return None, "缺少角色参数"
        if cls.find_by_name(name):
            return None, "角色名称已存在"
        if cls.find_by_code(code):
            return None, "角色标识已存在"

        role = RoleORM()
        role.name = name
        role.code = code
        role.desc = data.get("desc")
        role.save()
        return role, None

    @classmethod
    def update_role(cls, role_id: int, data: dict) -> tuple[RoleORM | None, str | None]:
        role = cls.find_by_id(role_id)
        if not role:
            return None, "角色不存在"

        name = data.get("name")
        code = data.get("code")
        if name and name != role.name and cls.find_by_name(name):
            return None, "角色名称已存在"
        if code and code != role.code and cls.find_by_code(code):
            return None, "角色标识已存在"

        update_data = data.copy()
        update_data.pop("permission_ids", None)
        role.update(update_data)
        return role, None

    @classmethod
    def delete_role(cls, role_id: int) -> tuple[bool, str | None]:
        role = cls.find_by_id(role_id)
        if not role:
            return False, "角色不存在"

        user_exists = (
            db.session.execute(
                db.select(UserORM).join(UserORM.role_list).where(RoleORM.id == role_id)
            )
            .scalars()
            .first()
            is not None
        )
        if user_exists:
            return False, "角色仍绑定用户，无法删除"

        role.delete()
        return True, None

    @classmethod
    def get_role_permission_ids(cls, role_id: int) -> list[int] | None:
        role = cls.find_by_id(role_id)
        if not role:
            return None

        own_permission_ids = []
        for permission in role.permissions:
            if permission.type == "auth":
                own_permission_ids.append(permission.id)
            elif permission.type == "path" and not permission.children:
                own_permission_ids.append(permission.id)
        return own_permission_ids

    @staticmethod
    def get_role_tree_options() -> list[dict]:
        role_list = RoleORM.query.all()
        return [{"label": role.name, "value": role.id} for role in role_list]

    @classmethod
    def assign_permissions(
        cls, role_id: int, permission_ids: list[int]
    ) -> tuple[bool, str | None]:
        role = cls.find_by_id(role_id)
        if not role:
            return False, "角色不存在"

        permission_objects = (
            db.session.execute(
                db.select(PermissionORM).where(PermissionORM.id.in_(permission_ids))
            )
            .scalars()
            .all()
            if permission_ids
            else []
        )
        role.permissions = permission_objects
        role.save()
        return True, None
