"""Pruebas del panel de Alerta Roja y protección de stock reservado (RF-04)."""

import pytest

from app.exceptions import (
    AlertaRojaActivaError,
    CantidadInvalidaError,
    StockInsuficienteError,
)
from app.models import CategoriaKit, RegistroInventario
from app.services import (
    activar_alerta_roja_simulada,
    confirmar_pedido_simulado,
    desactivar_alerta_roja_simulada,
    reservar_stock_proteccion_civil,
)


def test_bloqueo_stock_por_alerta_roja(kits_demo, usuario_admin) -> None:
    """Al activar Alerta Roja bloqueando kits, se impide la compra civil."""
    kit = kits_demo[CategoriaKit.FAMILIAR]
    estado = activar_alerta_roja_simulada(
        motivo="Prueba de alerta",
        bloquear_kits=True,
        usuario=usuario_admin,
    )
    assert estado.activa is True

    with pytest.raises(AlertaRojaActivaError):
        confirmar_pedido_simulado(items_solicitados={kit.id: 1})

    desactivar_alerta_roja_simulada(desbloquear_kits=True, usuario=usuario_admin)


def test_impedir_vender_stock_reservado(kits_demo, usuario_admin) -> None:
    """El stock reservado para Protección Civil nunca puede venderse."""
    kit = kits_demo[CategoriaKit.BLACKOUT]
    # Dejamos solo 2 disponibles (total 14, reservados 12)
    reservar_stock_proteccion_civil(kit.id, 12, usuario=usuario_admin)
    kit.refresh_from_db()
    assert kit.stock_disponible == 2

    with pytest.raises(StockInsuficienteError):
        confirmar_pedido_simulado(items_solicitados={kit.id: 3})


def test_impedir_reservar_mas_que_stock_total(kits_demo, usuario_admin) -> None:
    """No permite reservar más unidades de las existentes en stock_total."""
    kit = kits_demo[CategoriaKit.TRAUMA]
    with pytest.raises(CantidadInvalidaError):
        reservar_stock_proteccion_civil(
            kit.id,
            kit.stock_total + 1,
            usuario=usuario_admin,
        )


def test_reserva_registra_operacion_auditoria(kits_demo, usuario_admin) -> None:
    """Reservar unidades crea una traza en RegistroInventario."""
    kit = kits_demo[CategoriaKit.GOBAG]
    reservar_stock_proteccion_civil(kit.id, 6, usuario=usuario_admin)
    assert RegistroInventario.objects.filter(
        kit=kit,
        accion="RESERVA_PROTECCION_CIVIL",
    ).exists()


def test_acceso_restringido_panel_administrativo(
    client,
    kits_demo,
    usuario_ciudadano,
    usuario_admin,
) -> None:
    """Solo usuarios con is_staff pueden acceder a /panel-alerta/."""
    # Anónimo -> redirige al login
    resp_anon = client.get("/panel-alerta/")
    assert resp_anon.status_code == 302

    # Ciudadano autenticado sin is_staff -> 403 Forbidden
    client.force_login(usuario_ciudadano)
    resp_ciudadano = client.get("/panel-alerta/")
    assert resp_ciudadano.status_code == 403

    # Administrador staff -> 200 OK
    client.force_login(usuario_admin)
    resp_admin = client.get("/panel-alerta/")
    assert resp_admin.status_code == 200


def test_panel_admin_activa_y_desactiva_alerta_roja_por_http(
    client,
    kits_demo,
    usuario_admin,
) -> None:
    """Un administrador puede activar y desactivar la alerta simulada vía HTTP."""
    client.force_login(usuario_admin)
    resp_activar = client.post(
        "/panel-alerta/alerta/",
        {"accion": "activar", "motivo": "Prueba HTTP", "bloquear_todos": "1"},
    )
    assert resp_activar.status_code == 302
    assert RegistroInventario.objects.filter(accion="ACTIVAR_ALERTA_ROJA").exists()

    resp_desactivar = client.post(
        "/panel-alerta/alerta/",
        {"accion": "desactivar", "desbloquear_todos": "1"},
    )
    assert resp_desactivar.status_code == 302
    assert RegistroInventario.objects.filter(accion="DESACTIVAR_ALERTA_ROJA").exists()
