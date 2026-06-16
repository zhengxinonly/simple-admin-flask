from flask_jwt_extended import create_access_token, create_refresh_token

from apps.core.utils.tree import build_tree_from_flat_list
from apps.system.models import UserORM
from apps.system.repositories import UserRepository


class AuthService:
    @staticmethod
    def serialize_user(user: UserORM) -> dict:
        user_data = user.as_json()
        user_data.pop("password_hash", None)
        user_data["role_ids"] = [role.id for role in user.role_list]
        user_data["department_ids"] = [dept.id for dept in user.department_list]
        user_data["role_names"] = [role.name for role in user.role_list]
        user_data["role_codes"] = [role.code for role in user.role_list]
        user_data["permission_codes"] = list(
            {
                permission.code
                for role in user.role_list
                for permission in role.permissions
                if permission.code
            }
        )
        return user_data

    @staticmethod
    def authenticate_mobile(mobile: str, password: str) -> UserORM | None:
        user = UserRepository.find_user_by_mobile(mobile)
        if not user:
            return None
        if not user.check_password(password):
            return None
        return user

    @classmethod
    def login_payload(cls, user: UserORM) -> dict:
        payload = cls.serialize_user(user)
        payload["access_token"] = f"Bearer {create_access_token(user)}"
        payload["refresh_token"] = create_refresh_token(user)
        return payload

    @classmethod
    def oauth_login_payload(cls, user: UserORM) -> dict:
        return {
            "access_token": f"Bearer {create_access_token(user)}",
            "token_type": "bearer",
            "refresh_token": create_refresh_token(user),
            "user_info": cls.serialize_user(user),
        }

    @classmethod
    def build_menu_tree(cls, user: UserORM) -> list[dict]:
        permission_nodes = set()
        for role in user.role_list:
            for permission in role.permissions:
                if permission.type != "auth":
                    permission_nodes.add(permission)

        if not permission_nodes:
            return []

        permission_items = [permission.menu_json() for permission in permission_nodes]
        return build_tree_from_flat_list(permission_items)
