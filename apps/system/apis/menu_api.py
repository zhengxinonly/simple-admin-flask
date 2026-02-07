from collections import OrderedDict
from copy import deepcopy

from flask_jwt_extended import get_current_user, jwt_required

from ...core.utils.responses import JsonResponse
from ..orms import UserORM
from . import system_api


@system_api.get("/auth/menu")
@jwt_required()
def menus_api():
    rights_orm_list = set()
    # 获取当前用户
    current_user: UserORM = get_current_user()
    # 遍历当前用户的权限
    for role in current_user.role_list:
        for rights_orm in role.rights_list:
            # print(rights_orm, rights_orm.url)
            if rights_orm.type != "auth":
                rights_orm_list.add(rights_orm)

    if not rights_orm_list:
        return JsonResponse().set_body([]).ok()

    # 将权限生成为菜单
    rights_list = [rights_orm.menu_json() for rights_orm in rights_orm_list]
    rights_list.sort(key=lambda x: (x["pid"], x["id"]), reverse=True)
    menu_dict_list = OrderedDict()
    for menu_dict in rights_list:
        if menu_dict["id"] in menu_dict_list.keys():  # 如果当前节点已经存在与字典中
            # 当前节点添加子节点
            menu_dict["child"] = deepcopy(menu_dict_list[menu_dict["id"]])
            menu_dict["child"].sort(key=lambda item: item["sort"])
            # 删除子节点
            del menu_dict_list[menu_dict["id"]]

        if menu_dict["pid"] not in menu_dict_list:
            menu_dict_list[menu_dict["pid"]] = [menu_dict]
        else:
            menu_dict_list[menu_dict["pid"]].append(menu_dict)
    if not menu_dict_list.get(0):
        return (
            JsonResponse().set_msg("当前用户没有权限，请联系相关技术人员。").failure()
        )
    data = sorted(menu_dict_list.get(0), key=lambda item: item["sort"])
    return JsonResponse().set_body(data).ok()
