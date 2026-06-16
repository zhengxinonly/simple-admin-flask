import os

from flask import Flask

from apps.core import register_extensions
from apps.system import register_system
from configs import config


def create_app():
    app = Flask("simple-admin-flask")

    config_name = os.getenv("DEVELOPMENT_MODE", "dev")
    app.config.from_object(config.get(config_name))

    register_extensions(app)
    register_system(app)

    return app
