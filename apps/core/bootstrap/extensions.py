from flask import Flask

from apps.core.bootstrap.cli import register_cli_commands
from apps.core.bootstrap.logging import register_loguru
from apps.core.extensions import cors, db, jwt, migrate, redis_store


def register_extensions(app: Flask):
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)
    redis_store.init_app(app)

    register_cli_commands(app)
    register_loguru(app)
