from flask import request
from flask_jwt_extended import jwt_required

from apps.core.utils.responses import JsonResponse
from apps.system.services.dict import DictService

from . import system_api_v2


@system_api_v2.get("/dicts")
@jwt_required()
def get_dicts():
    page = request.args.get("page", default=1, type=int)
    size = request.args.get("size", default=10, type=int)
    key = request.args.get("key")
    pages, data = DictService.list_dicts(page=page, size=size, key=key)
    return (
        JsonResponse()
        .set_msg("获取字典数据成功")
        .set_table_info(pages)
        .set_body(data)
        .ok()
    )


@system_api_v2.get("/dicts/search")
@jwt_required()
def search_dict_options():
    dict_code = request.args.get("dict_code")
    data = DictService.search_dict_options(dict_code)
    return JsonResponse().set_msg("获取字典数据成功").set_body(data).ok()


@system_api_v2.post("/dicts")
@jwt_required()
def create_dict():
    data = request.get_json(silent=True) or {}
    dict_obj = DictService.create_dict(data)
    return (
        JsonResponse()
        .set_msg("新增字典成功")
        .set_body(DictService.serialize_dict(dict_obj))
        .ok()
    )


@system_api_v2.put("/dicts")
@jwt_required()
def update_dict():
    data = request.get_json(silent=True) or {}
    dict_id = data.get("id")
    if not dict_id:
        return JsonResponse().set_msg("缺少字典 ID").failure()
    dict_obj, error = DictService.update_dict(dict_id, data)
    if error == "字典不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    return (
        JsonResponse()
        .set_msg("修改字典成功")
        .set_body(DictService.serialize_dict(dict_obj))
        .ok()
    )


@system_api_v2.delete("/dicts/<int:rid>")
@jwt_required()
def delete_dict(rid: int):
    ok, error = DictService.delete_dict(rid)
    if error == "字典不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    if not ok:
        return JsonResponse().set_msg("删除字典失败").failure()
    return JsonResponse().set_msg("删除字典成功").ok()


@system_api_v2.delete("/dicts/batch-delete")
@jwt_required()
def batch_delete_dicts():
    data = request.get_json(silent=True) or {}
    result, error = DictService.batch_delete_dicts(data.get("ids", []))
    if error:
        return JsonResponse().set_msg(error).failure()
    return JsonResponse().set_msg("批量删除字典成功").set_body(result).ok()
