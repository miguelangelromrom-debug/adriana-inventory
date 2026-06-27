from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models.movement import Movement
from app.models.product import Product
from app.models.warehouse import Warehouse

movements_bp = Blueprint("movements", __name__, url_prefix="/movimientos")

@movements_bp.route("/")
@login_required
def index():
    movimientos = Movement.query.order_by(Movement.created_at.desc()).limit(50).all()
    return render_template("movements/index.html", movimientos=movimientos)

@movements_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def create():
    productos  = Product.query.order_by(Product.name).all()
    almacenes  = Warehouse.query.order_by(Warehouse.name).all()
    if request.method == "POST":
        tipo     = request.form["movement_type"]
        producto = Product.query.get_or_404(request.form["product_id"])
        cantidad = int(request.form["quantity"])

        # Actualizar stock según tipo
        if tipo == "entrada":
            producto.current_stock += cantidad
        elif tipo == "salida":
            if producto.current_stock < cantidad:
                flash("Stock insuficiente.", "danger")
                return redirect(url_for("movements.create"))
            producto.current_stock -= cantidad
        # transferencia: no cambia stock total, solo cambia ubicación (simplificado)

        m = Movement(
            product_id          = producto.id,
            movement_type       = tipo,
            quantity            = cantidad,
            origin_warehouse_id = request.form.get("origin_warehouse_id") or None,
            dest_warehouse_id   = request.form.get("dest_warehouse_id") or None,
            notes               = request.form.get("notes"),
            created_by          = current_user.id,
        )
        db.session.add(m)
        db.session.commit()
        flash("Movimiento registrado.", "success")
        return redirect(url_for("movements.index"))
    return render_template("movements/form.html", productos=productos, almacenes=almacenes)

@movements_bp.route("/api")
@login_required
def api_list():
    movimientos = Movement.query.order_by(Movement.created_at.desc()).limit(50).all()
    return jsonify([{
        "id": m.id, "type": m.movement_type,
        "product": m.product.name, "quantity": m.quantity,
        "created_at": m.created_at.isoformat()
    } for m in movimientos])
