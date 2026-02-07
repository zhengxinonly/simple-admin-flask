import hashlib
import os

from flask import request
from werkzeug.datastructures import FileStorage

from apps.core.utils.constant import OSS_URL
from apps.core.utils.responses import JsonResponse

from . import system_api


@system_api.post("/upload/order_img")
def upload_order_ims():
    # 1. 读取图片文件
    image: FileStorage = request.files.get("file")
    filename = image.filename
    content = image.read()

    hex_name = hashlib.md5(content).hexdigest()
    hex_filename = str(hex_name) + "." + filename.split(".")[-1]

    # 检查目录是否存在，不存在则创建
    upload_dir = "static/upload/order_ims/"
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir, exist_ok=True)

    file_path = upload_dir + hex_filename

    with open(file_path, mode="wb") as file:
        file.write(content)
    d = {"name": filename, "url": OSS_URL + file_path}
    return JsonResponse().set_body(d).ok()


@system_api.put("/upload/order_img")
def put_order_ims():
    # 1. 读取图片文件
    data = request.get_json()

    file_path = data.get("url").strip("/")
    # 暂时不删除
    if os.path.exists(file_path):
        os.remove(file_path)
    return JsonResponse().set_msg("删除图片成功").ok()
