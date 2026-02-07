from datetime import date, datetime
from json import JSONEncoder

from flask import Flask

from .init_cors import cors
from .init_db import db, migrate
from .init_jwt import jwt
from .init_loguru import register_loguru
from .init_redis import redis_store
from .init_script import register_script


class CustomJSONEncoder(JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime("%Y-%m-%d %H:%M:%S")
        elif isinstance(obj, date):
            return obj.strftime("%Y-%m-%d")
        else:
            return JSONEncoder.default(self, obj)


def register_extensions(app: Flask):
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)
    redis_store.init_app(app)

    register_script(app)
    register_loguru(app)

    app.json_encoder = CustomJSONEncoder
