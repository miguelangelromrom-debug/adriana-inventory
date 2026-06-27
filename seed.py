"""
Ejecutar una sola vez para poblar la base de datos con datos de demo.
  python seed.py
"""
from app import create_app, db
from app.models import User, Product, Warehouse

app = create_app()

with app.app_context():
    db.create_all()

    # Admin
    if not User.query.filter_by(username="admin").first():
        u = User(username="admin", email="admin@adriana.com", role="admin")
        u.set_password("admin123")
        db.session.add(u)

    # Almacenes
    if not Warehouse.query.first():
        db.session.add_all([
            Warehouse(name="Bodega Central",    location="Zona Industrial Norte"),
            Warehouse(name="Almacén Sur",       location="Av. Principal #204"),
            Warehouse(name="Depósito Aeropuerto", location="Terminal de Carga"),
        ])

    # Productos
    if not Product.query.first():
        db.session.add_all([
            Product(name="Laptop HP 15",        description="Laptop 15\" Intel i5",       price=850.00,  current_stock=0,   min_stock=5),
            Product(name="Monitor LG 24\"",     description="Monitor Full HD 24 pulgadas", price=220.00,  current_stock=3,   min_stock=4),
            Product(name="Teclado Mecánico",    description="Teclado RGB USB",             price=65.00,   current_stock=12,  min_stock=10),
            Product(name="Mouse Inalámbrico",   description="Mouse Bluetooth 2.4GHz",      price=28.00,   current_stock=2,   min_stock=8),
            Product(name="Cámara Web HD",       description="Webcam 1080p con micrófono",  price=45.00,   current_stock=7,   min_stock=5),
            Product(name="Disco SSD 1TB",       description="SSD NVMe M.2",               price=110.00,  current_stock=15,  min_stock=6),
            Product(name="Router WiFi 6",       description="Router AX1800",              price=95.00,   current_stock=1,   min_stock=3),
            Product(name="Cable HDMI 2m",       description="Cable HDMI 4K 2 metros",      price=8.50,    current_stock=30,  min_stock=15),
        ])

    db.session.commit()
    print("✅ Seed completado.")
    print("   Usuario: admin | Contraseña: admin123")
