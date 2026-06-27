# AdrIAna — Sistema de Gestión de Inventario

## Setup rápido

## Ejecutar estos comandos en el entorno virtual
py -m venv venv

## Posterior a ello encender el entorno
.\venv\Scripts\activate


```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Copiar variables de entorno
cp .env.example .env
# Editar .env con tu DATABASE_URL

# 3. Crear base de datos en PostgreSQL
createdb adriana_db

# 4. Inicializar migraciones
flask db init
flask db migrate -m "inicial"
flask db upgrade

# 5. Cargar datos de demo
python seed.py

# 6. Correr el servidor
python run.py
```

## Acceso
- URL: http://localhost:5000
- Usuario: `admin`
- Contraseña: `admin123`

## Rutas API REST
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /productos/api | Lista productos JSON |
| GET | /almacenes/api | Lista almacenes JSON |
| GET | /movimientos/api | Últimos 50 movimientos |
| GET | /api/alertas | Alertas AdrIAna |
| GET | /api/resumen | Resumen de stock |
