from flask import Flask

from apps.system.api import register_system_api_v2

from .views import register_admin_views


def register_system(app: Flask):
    register_admin_views(app)
    register_system_api_v2(app)
