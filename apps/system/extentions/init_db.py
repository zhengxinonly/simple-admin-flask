import json
from datetime import datetime

from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from loguru import logger

db = SQLAlchemy()
migrate = Migrate()


class BaseORM(db.Model):
    __abstract__ = True

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        from ..orms import RecycleORM

        recycle = RecycleORM()
        recycle.table_name = self.__class__.__name__

        def default(o):
            if isinstance(o, datetime):
                return o.isoformat()
            raise TypeError("Unserializable object {}".format(o))

        recycle.content = json.dumps(
            self.as_json(), default=default, ensure_ascii=False
        )
        recycle.save()
        logger.info(f"{recycle.table_name} {recycle.content}")
        db.session.delete(self)
        db.session.commit()

    def as_json(self):
        d = {}
        for c in self.__table__.columns:
            # 格式化输出时间（时间字段最后都要以 _at 结尾）
            if c.name.endswith("_at"):
                d[c.name] = getattr(self, c.name).strftime("%Y-%m-%d %H:%M:%S")
            else:
                d[c.name] = getattr(self, c.name)

        return d

    @classmethod
    def create(cls, data):
        orm_obj = cls()
        for key, value in data.items():
            setattr(orm_obj, key, value)
        cls.save(orm_obj)
        return orm_obj

    def update(self, data):
        for key, value in data.items():
            setattr(self, key, value)
        self.save()

    @classmethod
    def create_without_save(cls, data):
        orm_obj = cls()
        for key, value in data.items():
            setattr(orm_obj, key, value)
        # cls.save(orm_obj)
        return orm_obj


class StrIdORM(BaseORM):
    __abstract__ = True

    def as_json(self):
        d = super().as_json()
        d["id"] = str(d["id"])
        return d
