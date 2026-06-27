"""
AdrIAna — Motor de análisis de existencias.
Lógica de negocio pura: compara stock actual contra stock mínimo
y genera recomendaciones de reposición.
"""
from app.models.product import Product


def analizar_stock():
    productos = Product.query.all()
    alertas = []

    for p in productos:
        if p.current_stock <= p.min_stock:
            diferencia = p.min_stock - p.current_stock
            nivel = _nivel_urgencia(p.current_stock, p.min_stock)
            alertas.append({
                "id":           p.id,
                "nombre":       p.name,
                "stock_actual": p.current_stock,
                "stock_minimo": p.min_stock,
                "reponer":      max(diferencia, 1),
                "urgencia":     nivel,
            })

    orden = {"critico": 0, "advertencia": 1}
    alertas.sort(key=lambda x: orden.get(x["urgencia"], 2))
    return alertas


def _nivel_urgencia(actual, minimo):
    if actual == 0:
        return "critico"
    if actual <= minimo:
        return "advertencia"
    return "ok"


def resumen():
    productos = Product.query.all()
    total    = len(productos)
    criticos = sum(1 for p in productos if p.current_stock == 0)
    bajos    = sum(1 for p in productos if 0 < p.current_stock <= p.min_stock)
    ok       = total - criticos - bajos
    return {"total": total, "criticos": criticos, "bajos": bajos, "ok": ok}
