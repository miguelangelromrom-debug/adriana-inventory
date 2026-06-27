from app import db
from datetime import datetime

class Warehouse(db.Model):
    __tablename__ = "warehouses"

    id         = db.Column(db.Integer, primary_key=True)
    name       = db.Column(db.String(120), nullable=False)
    location   = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    movements_origin = db.relationship(
        "Movement", foreign_keys="Movement.origin_warehouse_id",
        backref="origin_warehouse", lazy=True
    )
    movements_dest = db.relationship(
        "Movement", foreign_keys="Movement.dest_warehouse_id",
        backref="dest_warehouse", lazy=True
    )

    def __repr__(self):
        return f"<Warehouse {self.name}>"
