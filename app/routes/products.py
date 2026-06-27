from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required
from app import db
from app.models.product import Product

products_bp = Blueprint("products", __name__, url_prefix="/productos")

@products_bp.route("/")
@login_required
def index():
    productos = Product.query.order_by(Product.name).all()
    return render_template("products/index.html", productos=productos)

@products_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        p = Product(
            name=request.form["name"],
            description=request.form.get("description"),
            price=request.form.get("price", 0),
            current_stock=request.form.get("current_stock", 0),
            min_stock=request.form.get("min_stock", 0),
        )
        db.session.add(p)
        db.session.commit()
        flash("Producto creado.", "success")
        return redirect(url_for("products.index"))
    return render_template("products/form.html", producto=None)

@products_bp.route("/<int:id>/editar", methods=["GET", "POST"])
@login_required
def edit(id):
    p = Product.query.get_or_404(id)
    if request.method == "POST":
        p.name          = request.form["name"]
        p.description   = request.form.get("description")
        p.price         = request.form.get("price", 0)
        p.current_stock = request.form.get("current_stock", 0)
        p.min_stock     = request.form.get("min_stock", 0)
        db.session.commit()
        flash("Producto actualizado.", "success")
        return redirect(url_for("products.index"))
    return render_template("products/form.html", producto=p)

@products_bp.route("/<int:id>/eliminar", methods=["POST"])
@login_required
def delete(id):
    p = Product.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    flash("Producto eliminado.", "warning")
    return redirect(url_for("products.index"))

# --- API REST ---
@products_bp.route("/api")
@login_required
def api_list():
    productos = Product.query.all()
    return jsonify([{
        "id": p.id, "name": p.name, "price": float(p.price),
        "current_stock": p.current_stock, "min_stock": p.min_stock,
        "low_stock": p.low_stock
    } for p in productos])
