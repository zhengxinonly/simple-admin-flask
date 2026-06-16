from flask import Blueprint

system_api_v2 = Blueprint("system_api_v2", __name__, url_prefix="/api/v1")


def register_system_api_v2(app):
    from . import areas as areas  # noqa: F401
    from . import auth as auth  # noqa: F401
    from . import dashboard as dashboard  # noqa: F401
    from . import departments as departments  # noqa: F401
    from . import dicts as dicts  # noqa: F401
    from . import permissions as permissions  # noqa: F401
    from . import roles as roles  # noqa: F401
    from . import uploads as uploads  # noqa: F401
    from . import users as users  # noqa: F401

    app.register_blueprint(system_api_v2)
