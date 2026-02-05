from flask import Blueprint, render_template
from flask_login import login_required # <--- IMPRESCINDIBLE

navigation_bp = Blueprint("navigation", __name__, url_prefix="/")

@navigation_bp.route("/")
@login_required # <--- ESTO ES EL CANDADO
def inicio():
    return render_template("paginas/inicio.html")