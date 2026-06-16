from flask import Blueprint, render_template

admin_bp = Blueprint("admin_view", __name__)


@admin_bp.route("/admin/")
@admin_bp.route("/admin/index.html")
def index():
    return render_template("admin/index.html")


@admin_bp.route("/admin/dash.html")
def dash():
    return render_template("admin/dash.html")


@admin_bp.route("/admin/login.html")
def login():
    return render_template("admin/login.html")


@admin_bp.route("/admin/register.html")
def register():
    return render_template("admin/register.html")


@admin_bp.route("/admin/reset_password.html")
def reset_password():
    return render_template("admin/reset_password.html")


@admin_bp.route("/admin/system/<path:page>.html")
def system_page(page: str):
    return render_template(f"admin/system/{page}.html")
