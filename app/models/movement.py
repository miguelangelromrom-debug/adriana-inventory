from app import db
from datetime import datetime

class Movement(db.Model):
    __tablename__ = "movements"

    id                   = db.Column(db.Integer, primary_key=True)
    product_id           = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    movement_type        = db.Column(db.String(20), nullable=False)   # entrada | salida | transferencia
    quantity             = db.Column(db.Integer, nullable=False)
    origin_warehouse_id  = db.Column(db.Integer, db.ForeignKey("warehouses.id"), nullable=True)
    dest_warehouse_id    = db.Column(db.Integer, db.ForeignKey("warehouses.id"), nullable=True)
    notes                = db.Column(db.Text, nullable=True)
    created_by           = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at           = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", backref="movements")

    def __repr__(self):
        return f"<Movement {self.movement_type} x{self.quantity}>"
