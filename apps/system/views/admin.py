from flask import Blueprint, render_template, send_from_directory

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


@admin_bp.route("/admin/system/department.html")
def department_view():
    return render_template("admin/system/department.html")


@admin_bp.route("/admin/system/rights.html")
def rights_view():
    return render_template("admin/system/rights.html")


@admin_bp.route("/admin/system/role.html")
def role_view():
    return render_template("admin/system/role.html")


@admin_bp.route("/admin/system/user.html")
def user_view():
    return render_template("admin/system/user.html")
