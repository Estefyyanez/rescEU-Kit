"""Servicio de gestión del carrito en sesión con validación de stock (RF-03)."""

from decimal import Decimal

from app.exceptions import (
    AlertaRojaActivaError,
    CantidadInvalidaError,
    StockInsuficienteError,
)
from app.models import Kit
from app.services.catalogo_service import obtener_kit_por_id
from app.services.logging_service import registrar_advertencia

CLAVE_SESION_CARRITO = "carrito_resceu"


def _leer_mapa_carrito(session) -> dict[str, int]:
    """Lee el diccionario de carrito de la sesión de forma segura."""
    mapa = session.get(CLAVE_SESION_CARRITO, {})
    if not isinstance(mapa, dict):
        return {}
    return {str(k): int(v) for k, v in mapa.items() if int(v) > 0}


def _guardar_mapa_carrito(session, mapa: dict[str, int]) -> None:
    """Persiste el diccionario del carrito en la sesión."""
    session[CLAVE_SESION_CARRITO] = mapa
    session.modified = True


def _validar_disponibilidad_kit(kit: Kit, cantidad_deseada: int) -> None:
    """Verifica que el kit no esté bloqueado y tenga stock disponible."""
    if kit.bloqueado_alerta:
        registrar_advertencia(
            "Intento de añadir kit bloqueado por alerta roja: sku=%s",
            kit.sku,
        )
        raise AlertaRojaActivaError(kit.nombre)

    disponible = kit.stock_disponible
    if cantidad_deseada > disponible:
        registrar_advertencia(
            "Intento de selección sin stock suficiente: sku=%s solicitadas=%s disponibles=%s",
            kit.sku,
            cantidad_deseada,
            disponible,
        )
        raise StockInsuficienteError(
            nombre_kit=kit.nombre,
            solicitadas=cantidad_deseada,
            disponibles=disponible,
        )


def agregar_al_carrito(session, kit_id: int, cantidad: int = 1) -> int:
    """Añade unidades de un kit al carrito validando stock disponible."""
    if cantidad < 1:
        raise CantidadInvalidaError("La cantidad a añadir debe ser al menos 1.")

    kit = obtener_kit_por_id(kit_id)
    mapa = _leer_mapa_carrito(session)
    clave = str(kit.id)
    cantidad_actual = mapa.get(clave, 0)
    nueva_cantidad = cantidad_actual + cantidad

    _validar_disponibilidad_kit(kit, nueva_cantidad)

    mapa[clave] = nueva_cantidad
    _guardar_mapa_carrito(session, mapa)
    return nueva_cantidad


def actualizar_cantidad_carrito(session, kit_id: int, cantidad: int) -> None:
    """Actualiza la cantidad de un kit en el carrito o lo elimina si es 0."""
    if cantidad < 0:
        raise CantidadInvalidaError("La cantidad no puede ser negativa.")

    mapa = _leer_mapa_carrito(session)
    clave = str(kit_id)

    if cantidad == 0:
        mapa.pop(clave, None)
        _guardar_mapa_carrito(session, mapa)
        return

    kit = obtener_kit_por_id(kit_id)
    _validar_disponibilidad_kit(kit, cantidad)
    mapa[clave] = cantidad
    _guardar_mapa_carrito(session, mapa)


def eliminar_del_carrito(session, kit_id: int) -> None:
    """Elimina por completo un kit del carrito."""
    mapa = _leer_mapa_carrito(session)
    mapa.pop(str(kit_id), None)
    _guardar_mapa_carrito(session, mapa)


def vaciar_carrito(session) -> None:
    """Limpia todos los elementos del carrito."""
    session.pop(CLAVE_SESION_CARRITO, None)
    session.modified = True


def obtener_items_para_pedido(session) -> dict[int, int]:
    """Devuelve el mapa {kit_id: cantidad} del carrito actual."""
    return {int(k): int(v) for k, v in _leer_mapa_carrito(session).items()}


def obtener_resumen_carrito(session) -> dict:
    """Calcula el detalle completo del carrito con subtotales y avisos."""
    mapa = _leer_mapa_carrito(session)
    kit_ids = [int(k) for k in mapa.keys()]
    kits_por_id = {kit.id: kit for kit in Kit.objects.filter(id__in=kit_ids)}

    items = []
    total_importe = Decimal("0.00")
    total_unidades = 0
    hay_incidencias = False

    for clave_id, cantidad in mapa.items():
        kit = kits_por_id.get(int(clave_id))
        if not kit:
            continue
        subtotal = kit.precio * cantidad
        total_importe += subtotal
        total_unidades += cantidad

        incidencia = None
        if kit.bloqueado_alerta:
            incidencia = "Bloqueado por Alerta Roja simulada."
            hay_incidencias = True
        elif cantidad > kit.stock_disponible:
            incidencia = (
                f"Solo quedan {kit.stock_disponible} unidad(es) disponibles."
            )
            hay_incidencias = True

        items.append(
            {
                "kit": kit,
                "cantidad": cantidad,
                "subtotal": subtotal,
                "incidencia": incidencia,
            }
        )

    return {
        "items": items,
        "total_importe": total_importe,
        "total_unidades": total_unidades,
        "hay_incidencias": hay_incidencias,
    }
