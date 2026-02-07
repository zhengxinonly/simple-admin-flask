from flask import request
from flask_sqlalchemy.pagination import Pagination

from apps.system.extentions import db
from apps.system.orms import DictsORM

from ...core.utils.responses import JsonResponse
from . import system_api


@system_api.get("/dict")
def role_list():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("size", default=10, type=int)
    # total = request.args.get("total", default=0, type=int)

    q = db.select(DictsORM)

    dict_code = request.args.get("dict_code")

    if dict_code:
        q = q.where(DictsORM.dict_code.like(f"%{dict_code}%"))

    pages: Pagination = db.paginate(q, page=page, per_page=per_page)
    return JsonResponse().set_msg("获取字典数据成功").set_table(pages).ok()


@system_api.post("/dict")
def create_role():
    data = request.get_json()
    dict_obj = DictsORM(**data)
    dict_obj.save()
    return JsonResponse().set_msg("新增字典成功").ok()


@system_api.put("/dict")
def change_role():
    data = request.get_json()
    rid = data["id"]
    del data["id"]

    dict_obj = DictsORM.query.get(rid)
    for key, value in data.items():
        setattr(dict_obj, key, value)
    dict_obj.save()
    return JsonResponse().set_msg("修改字典权限成功").ok()


@system_api.delete("/dict/<int:rid>")
def del_dict(rid):
    dict_obj = DictsORM.query.get(rid)
    dict_obj.delete()
    return JsonResponse().set_msg("删除字典成功").ok()


@system_api.get("/dict/search")
def search_dict():
    dict_code = request.args.get("dict_code")

    q = db.select(DictsORM)

    q = q.where(DictsORM.dict_code == dict_code)

    items = db.session.execute(q).scalars()

    rets = [{"label": item.dict_label, "value": item.dict_value} for item in items]
    return JsonResponse().set_msg("获取字典数据成功").set_body(rets).ok()
