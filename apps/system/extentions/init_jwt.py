from flask_jwt_extended import JWTManager

from apps.core.utils.response_code import ResponseCodeEnum
from apps.core.utils.responses import JsonResponse
from apps.system.orms.user import UserORM

jwt = JWTManager()


@jwt.user_identity_loader
def user_identity_lookup(user):
    return str(user.id)


@jwt.user_lookup_loader
def user_lookup_callback(_jwt_header, jwt_data):
    identity = int(jwt_data["sub"])
    user = UserORM.query.filter(UserORM.id == identity).one_or_none()
    return user


@jwt.expired_token_loader
def expired_token_callback(_jwt_header, jwt_data):
    return JsonResponse().set_code(ResponseCodeEnum.jwt_expired)


@jwt.unauthorized_loader
def missing_token_callback(error):
    return JsonResponse().set_code(ResponseCodeEnum.unauthorized)
