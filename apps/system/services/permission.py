from apps.core.extensions import db
from apps.system.models import PermissionORM


class PermissionService:
    @staticmethod
    def serialize_permission(permission: PermissionORM) -> dict:
        data = permission.as_json()
        data["status"] = bool(data.get("status"))
        data["pid"] = data.get("pid") or 0
        data["sort"] = data.get("sort") or 0
        data["children"] = []
        return data

    @classmethod
    def build_tree_node(cls, permission: PermissionORM) -> dict:
        data = cls.serialize_permission(permission)
        children = [cls.build_tree_node(child) for child in permission.children]
        children.sort(key=lambda item: item["sort"])
        data["children"] = children
        data["isParent"] = bool(children)
        return data

    @classmethod
    def list_permission_tree_table(
        cls,
        page: int = 1,
        per_page: int = 10,
        name: str | None = None,
        code: str | None = None,
    ):
        q = db.select(PermissionORM).where(PermissionORM.type == "menu")
        if name:
            q = q.where(PermissionORM.name.like(f"%{name}%"))
        if code:
            q = q.where(PermissionORM.code.like(f"%{code}%"))

        pages = db.paginate(q, page=page, per_page=per_page, error_out=False)
        data = [cls.build_tree_node(item) for item in pages.items]
        data.sort(key=lambda item: item["sort"])
        return pages, data

    @classmethod
    def get_tree(cls) -> list[dict]:
        permissions = db.session.execute(db.select(PermissionORM)).scalars().all()
        permission_dict = {permission.id: permission for permission in permissions}
        root_nodes = [
            permission
            for permission in permissions
            if (permission.pid or 0) == 0 or permission.pid not in permission_dict
        ]
        data = [cls.build_tree_node(item) for item in root_nodes]
        data.sort(key=lambda item: item["sort"])
        return data

    @staticmethod
    def find_by_id(permission_id: int) -> PermissionORM | None:
        return PermissionORM.query.get(permission_id)

    @staticmethod
    def find_by_code(code: str) -> PermissionORM | None:
        return PermissionORM.query.filter(PermissionORM.code == code).one_or_none()

    @classmethod
    def create_permission(cls, data: dict) -> tuple[PermissionORM | None, str | None]:
        code = data.get("code")
        if code and cls.find_by_code(code):
            return None, "权限编码已存在"

        payload = data.copy()
        payload["pid"] = payload.get("pid") or 0
        payload["sort"] = payload.get("sort") or 0
        payload.pop("create_at", None)
        payload.pop("id", None)

        permission = PermissionORM(**payload)
        permission.save()
        return permission, None

    @classmethod
    def update_permission(
        cls, permission_id: int, data: dict
    ) -> tuple[PermissionORM | None, str | None]:
        permission = cls.find_by_id(permission_id)
        if not permission:
            return None, "权限不存在"

        code = data.get("code")
        if code and code != permission.code:
            exists = cls.find_by_code(code)
            if exists and exists.id != permission_id:
                return None, "权限编码已存在"

        permission.code = data.get("code", permission.code)
        permission.name = data.get("name", permission.name)
        permission.pid = data.get("pid", permission.pid)
        permission.sort = data.get("sort", permission.sort)
        permission.status = data.get("status", permission.status)
        permission.type = data.get("type", permission.type)
        permission.url = data.get("url", permission.url)
        if "icon_sign" in data and hasattr(permission, "icon_sign"):
            permission.icon_sign = data.get("icon_sign")
        if "open_type" in data and hasattr(permission, "open_type"):
            permission.open_type = data.get("open_type")
        permission.save()
        return permission, None

    @classmethod
    def delete_permission(cls, permission_id: int) -> tuple[bool, str | None]:
        permission = cls.find_by_id(permission_id)
        if not permission:
            return False, "权限不存在"
        permission.delete()
        return True, None

    @classmethod
    def batch_delete_permissions(
        cls,
        permission_ids: list[int],
    ) -> tuple[bool, str | None]:
        if not permission_ids:
            return False, "请提供权限 ID 列表"
        for permission_id in permission_ids:
            permission = cls.find_by_id(permission_id)
            if permission:
                permission.delete()
        return True, None
