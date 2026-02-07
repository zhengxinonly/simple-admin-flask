from flask import request

from apps.core.utils.responses import JsonResponse
from apps.system.crud import AreaCrud

from . import system_api


@system_api.get("/area/province")
def get_province():
    data = AreaCrud.get_province()
    return JsonResponse().set_body(dict(data)).ok()


@system_api.get("/area/city")
def get_city():
    province_code = request.args.get("province")
    data = AreaCrud.get_city(province_code)
    return JsonResponse().set_body(dict(data)).ok()


@system_api.get("/area/area")
def get_area():
    city_code = request.args.get("city")
    data = AreaCrud.get_area(city_code)
    return JsonResponse().set_body(dict(data)).ok()
