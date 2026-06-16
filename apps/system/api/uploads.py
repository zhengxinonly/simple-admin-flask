from flask import request
from flask_jwt_extended import jwt_required

from apps.core.utils.responses import JsonResponse
from apps.system.services.upload import UploadService

from . import system_api_v2


@system_api_v2.post("/uploads/order-images")
@jwt_required()
def upload_order_image():
    image = request.files.get("file")
    if image is None:
        return JsonResponse().set_msg("缺少上传文件").failure()

    data, error = UploadService.save_order_image(image.filename, image.read())
    if error:
        return JsonResponse().set_msg(error).failure()
    return JsonResponse().set_msg("上传图片成功").set_body(data).ok()


@system_api_v2.delete("/uploads/order-images")
@jwt_required()
def delete_order_image():
    data = request.get_json(silent=True) or {}
    ok, error = UploadService.delete_uploaded_file(data.get("url"))
    if error == "文件不存在":
        return JsonResponse().set_msg(error).not_found()
    if error:
        return JsonResponse().set_msg(error).failure()
    if not ok:
        return JsonResponse().set_msg("删除图片失败").failure()
    return JsonResponse().set_msg("删除图片成功").ok()
