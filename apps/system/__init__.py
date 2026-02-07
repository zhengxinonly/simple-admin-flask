from flask import Flask

from apps.system.apis import register_system_api

from .extentions import register_extensions
from .views import register_admin_views


def register_system(app: Flask):
    register_admin_views(app)
    register_extensions(app)
    register_system_api(app)
