from flask import request
from flask_jwt_extended import jwt_required

from apps.core.utils.responses import JsonResponse
from apps.system.services.area import AreaService

from . import system_api_v2


@system_api_v2.get("/areas/provinces")
@jwt_required()
def get_provinces():
    return (
        JsonResponse()
        .set_msg("获取省份数据成功")
        .set_body(AreaService.get_provinces())
        .ok()
    )


@system_api_v2.get("/areas/cities")
@jwt_required()
def get_cities():
    data, error = AreaService.get_cities(request.args.get("province"))
    if error:
        return JsonResponse().set_msg(error).failure()
    return JsonResponse().set_msg("获取城市数据成功").set_body(data).ok()


@system_api_v2.get("/areas/districts")
@jwt_required()
def get_districts():
    data, error = AreaService.get_areas(request.args.get("city"))
    if error:
        return JsonResponse().set_msg(error).failure()
    return JsonResponse().set_msg("获取区县数据成功").set_body(data).ok()
