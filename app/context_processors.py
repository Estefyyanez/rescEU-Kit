"""Procesadores de contexto globales para las plantillas de rescEU-Kit."""

from app.services.alerta_service import obtener_estado_alerta
from app.services.carrito_service import _leer_mapa_carrito


def resceu_global_context(request) -> dict:
    """Inyecta el contador del carrito y el estado de alerta en todas las vistas."""
    mapa = _leer_mapa_carrito(request.session)
    total_unidades = sum(mapa.values())
    try:
        estado_alerta = obtener_estado_alerta()
    except Exception:
        estado_alerta = None

    return {
        "carrito_total_unidades": total_unidades,
        "estado_alerta_global": estado_alerta,
    }
