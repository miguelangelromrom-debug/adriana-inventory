from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from app.services import adriana

alerts_bp = Blueprint("alerts", __name__)

@alerts_bp.route("/dashboard")
@login_required
def dashboard():
    alertas = adriana.analizar_stock()
    resumen = adriana.resumen()
    return render_template("alerts/dashboard.html", alertas=alertas, resumen=resumen)

@alerts_bp.route("/api/alertas")
@login_required
def api_alertas():
    return jsonify(adriana.analizar_stock())

@alerts_bp.route("/api/resumen")
@login_required
def api_resumen():
    return jsonify(adriana.resumen())
