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
        from apps.system.models import RecycleORM

        recycle = RecycleORM()
        recycle.table_name = self.__class__.__name__

        def default(o):
            if isinstance(o, datetime):
                return o.isoformat()
            raise TypeError(f"Unserializable object {o}")

        recycle.content = json.dumps(
            self.as_json(),
            default=default,
            ensure_ascii=False,
        )

        try:
            db.session.add(recycle)
            db.session.delete(self)
            db.session.commit()
            logger.info(f"{recycle.table_name} {recycle.content}")
        except Exception:
            db.session.rollback()
            raise

    def as_json(self):
        data = {}
        for column in self.__table__.columns:
            value = getattr(self, column.name)
            if column.name.endswith("_at") and value is not None:
                data[column.name] = value.strftime("%Y-%m-%d %H:%M:%S")
            else:
                data[column.name] = value
        return data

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
        return orm_obj
