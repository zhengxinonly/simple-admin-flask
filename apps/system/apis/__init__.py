from flask import Blueprint

system_api = Blueprint("system_api", __name__, url_prefix="/api/v1")  # isort: skip


def register_system_api(app):
    from . import area_api as area_api
    from . import department_api as department_api
    from . import dict_api as dict_api
    from . import menu_api as menu_api
    from . import passport_api as passport_api
    from . import rights_api as rights_api
    from . import role_api as role_api
    from . import upload_api as upload_api
    from . import user_api as user_api

    app.register_blueprint(system_api)
