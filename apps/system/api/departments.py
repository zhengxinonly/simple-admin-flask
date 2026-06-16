from flask import request
from flask_jwt_extended import jwt_required

from apps.core.utils.responses import JsonResponse
from apps.system.services.department import DepartmentService

from . import system_api_v2


@system_api_v2.get("/departments")
@jwt_required()
def get_departments():
    page = request.args.get("page", default=1, type=int)
    size = request.args.get("size", default=10, type=int)
    name = request.args.get("name")
    leader = request.args.get("leader")
    pages, data = DepartmentService.list_departments(
        page=page, size=size, name=name, leader=leader
    )
    return JsonResponse().set_table_info(pages).set_body(data).ok()


@system_api_v2.get("/departments/tree-select")
@jwt_required()
def get_department_tree():
    return JsonResponse().set_body(DepartmentService.get_department_tree_options()).ok()


@system_api_v2.post("/departments")
@jwt_required()
def create_department():
    data = request.get_json(silent=True) or {}
    department = DepartmentService.create_department(data)
    return (
        JsonResponse()
        .set_body(DepartmentService.serialize_department(department))
        .set_msg("新增部门成功")
        .ok()
    )


@system_api_v2.put("/departments")
@jwt_required()
def update_department():
    data = request.get_json(silent=True) or {}
    department_id = data.get("id")
    if not department_id:
        return JsonResponse().set_msg("缺少部门 ID").failure()
    department, error = DepartmentService.update_department(department_id, data)
    if error == "部门不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    return (
        JsonResponse()
        .set_body(DepartmentService.serialize_department(department))
        .set_msg("修改部门成功")
        .ok()
    )


@system_api_v2.delete("/departments/<int:rid>")
@jwt_required()
def delete_department(rid: int):
    ok, error = DepartmentService.delete_department(rid)
    if error == "部门不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    if not ok:
        return JsonResponse().set_msg("删除部门失败").failure()
    return JsonResponse().set_msg("删除部门成功").ok()


@system_api_v2.delete("/departments/batch-delete")
@jwt_required()
def batch_delete_department():
    data = request.get_json(silent=True) or {}
    result, error = DepartmentService.batch_delete_departments(data.get("ids", []))
    if error:
        return JsonResponse().set_msg(error).failure()
    return JsonResponse().set_body(result).set_msg("批量删除部门成功").ok()
