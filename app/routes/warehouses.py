from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required
from app import db
from app.models.warehouse import Warehouse

warehouses_bp = Blueprint("warehouses", __name__, url_prefix="/almacenes")

@warehouses_bp.route("/")
@login_required
def index():
    almacenes = Warehouse.query.order_by(Warehouse.name).all()
    return render_template("warehouses/index.html", almacenes=almacenes)

@warehouses_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        w = Warehouse(name=request.form["name"], location=request.form.get("location"))
        db.session.add(w)
        db.session.commit()
        flash("Almacén creado.", "success")
        return redirect(url_for("warehouses.index"))
    return render_template("warehouses/form.html", almacen=None)

@warehouses_bp.route("/<int:id>/editar", methods=["GET", "POST"])
@login_required
def edit(id):
    w = Warehouse.query.get_or_404(id)
    if request.method == "POST":
        w.name     = request.form["name"]
        w.location = request.form.get("location")
        db.session.commit()
        flash("Almacén actualizado.", "success")
        return redirect(url_for("warehouses.index"))
    return render_template("warehouses/form.html", almacen=w)

@warehouses_bp.route("/<int:id>/eliminar", methods=["POST"])
@login_required
def delete(id):
    w = Warehouse.query.get_or_404(id)
    db.session.delete(w)
    db.session.commit()
    flash("Almacén eliminado.", "warning")
    return redirect(url_for("warehouses.index"))

@warehouses_bp.route("/api")
@login_required
def api_list():
    almacenes = Warehouse.query.all()
    return jsonify([{"id": w.id, "name": w.name, "location": w.location} for w in almacenes])
