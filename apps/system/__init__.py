from flask import Flask

from apps.system.apis import register_system_api

from .extentions import register_extensions


def register_system(app: Flask):
    register_extensions(app)
    register_system_api(app)
