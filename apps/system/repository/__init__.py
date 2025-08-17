from ..orms import AreaORM, RoleORM, UserORM
from .user_repo import AreaRepo, RoleRepo, UserRepo

areaRepo = AreaRepo(AreaORM)
userRepo = UserRepo(UserORM)
roleRepo = RoleRepo(RoleORM)
__all__ = [areaRepo, userRepo, roleRepo]
