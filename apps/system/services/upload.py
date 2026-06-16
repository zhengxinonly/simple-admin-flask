import hashlib
from pathlib import Path

from apps.core.utils.constant import OSS_URL


class UploadService:
    upload_dir = Path("static/upload/order_ims")

    @classmethod
    def save_order_image(
        cls,
        filename: str | None,
        content: bytes,
    ) -> tuple[dict | None, str | None]:
        if not content:
            return None, "上传文件不能为空"

        safe_filename = Path(filename or "upload.bin").name
        extension = (
            safe_filename.rsplit(".", maxsplit=1)[-1] if "." in safe_filename else "bin"
        )
        hex_filename = f"{hashlib.md5(content).hexdigest()}.{extension}"

        cls.upload_dir.mkdir(parents=True, exist_ok=True)
        file_path = cls.upload_dir / hex_filename
        file_path.write_bytes(content)

        return {
            "name": safe_filename,
            "url": OSS_URL + str(file_path).replace("\\", "/"),
        }, None

    @classmethod
    def delete_uploaded_file(cls, url: str | None) -> tuple[bool, str | None]:
        normalized_url = (url or "").strip()
        if not normalized_url:
            return False, "待删除文件地址不能为空"

        oss_url = OSS_URL.rstrip("/")
        relative_path = (
            normalized_url[len(oss_url) :].lstrip("/")
            if oss_url and normalized_url.startswith(oss_url)
            else normalized_url.lstrip("/")
        )
        if not relative_path:
            return False, "待删除文件地址无效"

        upload_root = cls.upload_dir.resolve()
        resolved_file = Path(relative_path).resolve()
        try:
            resolved_file.relative_to(upload_root)
        except ValueError:
            return False, "仅允许删除上传目录中的文件"

        if not resolved_file.exists():
            return False, "文件不存在"

        resolved_file.unlink()
        return True, None
