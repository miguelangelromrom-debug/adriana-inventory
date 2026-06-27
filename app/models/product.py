from app import db
from datetime import datetime

class Product(db.Model):
    __tablename__ = "products"

    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(120), nullable=False)
    description   = db.Column(db.Text, nullable=True)
    price         = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    current_stock = db.Column(db.Integer, nullable=False, default=0)
    min_stock     = db.Column(db.Integer, nullable=False, default=0)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    movements = db.relationship("Movement", backref="product", lazy=True)

    @property
    def low_stock(self):
        return self.current_stock <= self.min_stock

    def __repr__(self):
        return f"<Product {self.name}>"
