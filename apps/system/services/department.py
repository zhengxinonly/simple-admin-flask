from apps.core.extensions import db
from apps.system.models import DepartmentORM


class DepartmentService:
    @staticmethod
    def serialize_department(department: DepartmentORM) -> dict:
        data = department.as_json()
        data["enable"] = bool(data.get("enable"))
        data["pid"] = data.get("pid") or 0
        data["sort"] = data.get("sort") or 0
        data["children"] = []
        return data

    @classmethod
    def build_tree_node(cls, department: DepartmentORM) -> dict:
        data = cls.serialize_department(department)
        children = [cls.build_tree_node(child) for child in department.children]
        children.sort(key=lambda item: item["sort"])
        data["children"] = children
        data["isParent"] = bool(children)
        return data

    @classmethod
    def list_departments(
        cls,
        page: int = 1,
        size: int = 10,
        name: str | None = None,
        leader: str | None = None,
    ):
        q = db.select(DepartmentORM).where(DepartmentORM.pid == 0)
        if name:
            q = q.where(DepartmentORM.name.like(f"%{name}%"))
        if leader:
            q = q.where(DepartmentORM.leader.like(f"%{leader}%"))
        pages = db.paginate(q, page=page, per_page=size, error_out=False)
        data = [cls.build_tree_node(item) for item in pages.items]
        data.sort(key=lambda item: item["sort"])
        return pages, data

    @classmethod
    def get_department_tree_options(cls) -> list[dict]:
        q = db.select(DepartmentORM).where(DepartmentORM.pid == 0)
        items = db.session.execute(q).scalars()
        data = []
        for item in items:
            node = {"value": item.id, "label": item.name, "children": []}
            if item.children:
                node["isParent"] = True
            for child in item.children:
                child_node = {"value": child.id, "label": child.name, "children": []}
                if child.children:
                    child_node["isParent"] = True
                for grandchild in child.children:
                    child_node["children"].append(
                        {"value": grandchild.id, "label": grandchild.name}
                    )
                node["children"].append(child_node)
            data.append(node)
        return data

    @staticmethod
    def find_by_id(department_id: int) -> DepartmentORM | None:
        return DepartmentORM.query.get(department_id)

    @classmethod
    def create_department(cls, data: dict) -> DepartmentORM:
        department = DepartmentORM(**data)
        department.save()
        return department

    @classmethod
    def update_department(
        cls, department_id: int, data: dict
    ) -> tuple[DepartmentORM | None, str | None]:
        department = cls.find_by_id(department_id)
        if not department:
            return None, "部门不存在"

        update_data = data.copy()
        update_data.pop("id", None)
        update_data.pop("update_at", None)
        for key, value in update_data.items():
            setattr(department, key, value)
        department.save()
        return department, None

    @classmethod
    def delete_department(cls, department_id: int) -> tuple[bool, str | None]:
        department = cls.find_by_id(department_id)
        if not department:
            return False, "部门不存在"
        department.delete()
        return True, None

    @classmethod
    def batch_delete_departments(cls, ids: list[int]) -> tuple[dict | None, str | None]:
        if not ids:
            return None, "请提供部门 ID 列表"
        deleted = 0
        for department_id in ids:
            department = cls.find_by_id(department_id)
            if department:
                department.delete()
                deleted += 1
        return {"deleted": deleted, "requested": len(ids)}, None
