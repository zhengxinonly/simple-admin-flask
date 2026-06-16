from flask import Flask, send_from_directory

from .admin import admin_bp
from .index import index_bp


def register_admin_views(app: Flask):
    app.register_blueprint(index_bp)
    app.register_blueprint(admin_bp)
    app.add_url_rule("/favicon.ico", "favicon", favicon)


def favicon():
    return send_from_directory(directory="static", path="favicon.ico")
