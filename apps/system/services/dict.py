from apps.core.extensions import db
from apps.system.models import DictsORM


class DictService:
    @staticmethod
    def serialize_dict(dict_obj: DictsORM) -> dict:
        data = dict_obj.as_json()
        data["is_default"] = bool(data.get("is_default"))
        data["dict_sort"] = data.get("dict_sort") or 0
        return data

    @staticmethod
    def find_by_id(dict_id: int) -> DictsORM | None:
        return DictsORM.query.get(dict_id)

    @classmethod
    def list_dicts(cls, page: int = 1, size: int = 10, key: str | None = None):
        q = db.select(DictsORM)
        if key:
            q = q.where(
                (DictsORM.dict_code.like(f"%{key}%"))
                | (DictsORM.dict_label.like(f"%{key}%"))
                | (DictsORM.dict_value.like(f"%{key}%"))
            )
        pages = db.paginate(q, page=page, per_page=size, error_out=False)
        data = [cls.serialize_dict(item) for item in pages.items]
        return pages, data

    @classmethod
    def create_dict(cls, data: dict) -> DictsORM:
        dict_obj = DictsORM(**data)
        dict_obj.save()
        return dict_obj

    @classmethod
    def update_dict(
        cls,
        dict_id: int,
        data: dict,
    ) -> tuple[DictsORM | None, str | None]:
        dict_obj = cls.find_by_id(dict_id)
        if not dict_obj:
            return None, "字典不存在"
        update_data = data.copy()
        update_data.pop("id", None)
        for key, value in update_data.items():
            setattr(dict_obj, key, value)
        dict_obj.save()
        return dict_obj, None

    @classmethod
    def delete_dict(cls, dict_id: int) -> tuple[bool, str | None]:
        dict_obj = cls.find_by_id(dict_id)
        if not dict_obj:
            return False, "字典不存在"
        dict_obj.delete()
        return True, None

    @classmethod
    def batch_delete_dicts(cls, ids: list[int]) -> tuple[dict | None, str | None]:
        if not ids:
            return None, "请提供字典 ID 列表"
        deleted = 0
        for dict_id in ids:
            dict_obj = cls.find_by_id(dict_id)
            if dict_obj:
                dict_obj.delete()
                deleted += 1
        return {"deleted": deleted, "requested": len(ids)}, None

    @staticmethod
    def search_dict_options(dict_code: str | None) -> list[dict]:
        q = db.select(DictsORM)
        if dict_code:
            q = q.where(DictsORM.dict_code == dict_code)
        items = db.session.execute(q).scalars()
        return [{"label": item.dict_label, "value": item.dict_value} for item in items]
