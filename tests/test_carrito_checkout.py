"""Pruebas de carrito, checkout simulado y transacciones ACID (RF-03, RNF-03)."""

import pytest

from app.exceptions import CantidadInvalidaError, StockInsuficienteError
from app.models import CategoriaKit, Pedido
from app.services import (
    actualizar_cantidad_carrito,
    agregar_al_carrito,
    confirmar_pedido_simulado,
    eliminar_del_carrito,
    obtener_resumen_carrito,
)


def test_anadir_producto_al_carrito(client, kits_demo) -> None:
    """Añade un kit disponible al carrito en sesión."""
    kit = kits_demo[CategoriaKit.FAMILIAR]
    sesion = client.session
    cantidad = agregar_al_carrito(sesion, kit.id, 2)
    assert cantidad == 2
    resumen = obtener_resumen_carrito(sesion)
    assert resumen["total_unidades"] == 2


def test_modificar_cantidad_y_eliminar_del_carrito(client, kits_demo) -> None:
    """Permite modificar la cantidad y eliminar un producto del carrito."""
    kit = kits_demo[CategoriaKit.BLACKOUT]
    sesion = client.session
    agregar_al_carrito(sesion, kit.id, 1)
    actualizar_cantidad_carrito(sesion, kit.id, 3)
    assert obtener_resumen_carrito(sesion)["total_unidades"] == 3

    eliminar_del_carrito(sesion, kit.id)
    assert obtener_resumen_carrito(sesion)["total_unidades"] == 0


def test_impedir_anadir_mas_que_stock_disponible(client, kits_demo) -> None:
    """No permite añadir al carrito más unidades que el stock disponible real."""
    kit = kits_demo[CategoriaKit.GOBAG]
    disponible = kit.stock_disponible
    with pytest.raises(StockInsuficienteError):
        agregar_al_carrito(client.session, kit.id, disponible + 1)


def test_confirmacion_pedido_y_actualizacion_inventario(kits_demo) -> None:
    """Confirmar un pedido simulado crea el pedido y descuenta stock_total."""
    kit = kits_demo[CategoriaKit.FAMILIAR]
    stock_inicial = kit.stock_total

    pedido = confirmar_pedido_simulado(
        items_solicitados={kit.id: 2},
        datos_contacto={"nombre": "Prueba Demo", "telefono": "600123123"},
        resumen_calculo={
            "adultos": 2,
            "ninos": 2,
            "mayores": 0,
            "litros_agua_total": 36,
            "calorias_totales": 24000,
        },
    )

    kit.refresh_from_db()
    assert pedido.codigo_pedido.startswith("RESCEU-")
    assert pedido.lineas.count() == 1
    assert kit.stock_total == stock_inicial - 2


def test_integridad_transaccional_rollback_si_falla_una_linea(kits_demo) -> None:
    """Si falla una línea por stock insuficiente, hace rollback de todo el pedido."""
    kit_ok = kits_demo[CategoriaKit.FAMILIAR]
    kit_sin_stock = kits_demo[CategoriaKit.TRAUMA]
    stock_inicial_ok = kit_ok.stock_total

    with pytest.raises(StockInsuficienteError):
        confirmar_pedido_simulado(
            items_solicitados={
                kit_ok.id: 2,
                kit_sin_stock.id: kit_sin_stock.stock_disponible + 5,
            }
        )

    kit_ok.refresh_from_db()
    assert kit_ok.stock_total == stock_inicial_ok
    assert Pedido.objects.count() == 0


def test_confirmar_pedido_vacio_lanza_error(kits_demo) -> None:
    """No se puede confirmar un pedido sin artículos."""
    with pytest.raises(CantidadInvalidaError):
        confirmar_pedido_simulado(items_solicitados={})
