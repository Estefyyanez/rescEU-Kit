"""Servicio administrativo para reserva de stock y Alerta Roja simulada (RF-04)."""

from django.db import transaction

from app.exceptions import CantidadInvalidaError, ProductoNoDisponibleError
from app.models import EstadoAlerta, Kit, NivelEstadoAlerta, RegistroInventario
from app.services.logging_service import registrar_advertencia, registrar_info


def obtener_estado_alerta() -> EstadoAlerta:
    """Devuelve el registro único de estado de alerta simulada."""
    estado, _ = EstadoAlerta.objects.get_or_create(
        pk=1,
        defaults={
            "activa": False,
            "nivel": NivelEstadoAlerta.NORMAL,
            "motivo": "Operación ordinaria de demostración.",
        },
    )
    return estado


@transaction.atomic
def reservar_stock_proteccion_civil(
    kit_id: int,
    cantidad_reservada: int,
    usuario=None,
) -> Kit:
    """Fija las unidades reservadas para Protección Civil de un kit."""
    if cantidad_reservada < 0:
        raise CantidadInvalidaError(
            "La cantidad reservada no puede ser negativa."
        )

    try:
        kit = Kit.objects.select_for_update().get(pk=kit_id)
    except Kit.DoesNotExist as exc:
        raise ProductoNoDisponibleError(f"Kit #{kit_id}") from exc

    if cantidad_reservada > kit.stock_total:
        raise CantidadInvalidaError(
            f"No se pueden reservar {cantidad_reservada} unidades porque el stock "
            f"total de '{kit.nombre}' es {kit.stock_total}."
        )

    anterior = kit.stock_reservado
    kit.stock_reservado = cantidad_reservada
    kit.save(update_fields=["stock_reservado", "actualizado_en"])

    detalle = (
        f"Reserva Protección Civil actualizada en '{kit.sku}': "
        f"{anterior} -> {cantidad_reservada} unidades "
        f"(disponible para venta simulada: {kit.stock_disponible})."
    )
    RegistroInventario.objects.create(
        kit=kit,
        usuario=usuario if getattr(usuario, "is_authenticated", False) else None,
        accion="RESERVA_PROTECCION_CIVIL",
        detalle=detalle,
    )
    registrar_info(detalle)
    return kit


@transaction.atomic
def actualizar_stock_total(
    kit_id: int,
    nuevo_stock_total: int,
    usuario=None,
) -> Kit:
    """Actualiza el stock físico total de un kit sin vulnerar reservas."""
    if nuevo_stock_total < 0:
        raise CantidadInvalidaError("El stock total no puede ser negativo.")

    try:
        kit = Kit.objects.select_for_update().get(pk=kit_id)
    except Kit.DoesNotExist as exc:
        raise ProductoNoDisponibleError(f"Kit #{kit_id}") from exc

    if nuevo_stock_total < kit.stock_reservado:
        raise CantidadInvalidaError(
            f"El stock total ({nuevo_stock_total}) no puede ser inferior al "
            f"stock ya reservado ({kit.stock_reservado})."
        )

    anterior = kit.stock_total
    kit.stock_total = nuevo_stock_total
    kit.save(update_fields=["stock_total", "actualizado_en"])

    detalle = (
        f"Stock total modificado en '{kit.sku}': "
        f"{anterior} -> {nuevo_stock_total} unidades."
    )
    RegistroInventario.objects.create(
        kit=kit,
        usuario=usuario if getattr(usuario, "is_authenticated", False) else None,
        accion="AJUSTE_STOCK_TOTAL",
        detalle=detalle,
    )
    registrar_info(detalle)
    return kit


@transaction.atomic
def alternar_bloqueo_kit(
    kit_id: int,
    bloquear: bool,
    usuario=None,
) -> Kit:
    """Bloquea o desbloquea un kit individual ante una alerta simulada."""
    try:
        kit = Kit.objects.select_for_update().get(pk=kit_id)
    except Kit.DoesNotExist as exc:
        raise ProductoNoDisponibleError(f"Kit #{kit_id}") from exc

    kit.bloqueado_alerta = bloquear
    kit.save(update_fields=["bloqueado_alerta", "actualizado_en"])

    accion = "BLOQUEO_KIT_ALERTA" if bloquear else "DESBLOQUEO_KIT_ALERTA"
    detalle = (
        f"{'Bloqueado' if bloquear else 'Desbloqueado'} '{kit.sku}' "
        f"para venta civil (simulación)."
    )
    RegistroInventario.objects.create(
        kit=kit,
        usuario=usuario if getattr(usuario, "is_authenticated", False) else None,
        accion=accion,
        detalle=detalle,
    )
    registrar_advertencia(detalle) if bloquear else registrar_info(detalle)
    return kit


@transaction.atomic
def activar_alerta_roja_simulada(
    motivo: str = "Simulación académica de emergencia territorial.",
    bloquear_kits: bool = True,
    usuario=None,
) -> EstadoAlerta:
    """Activa el estado global de Alerta Roja simulada y bloquea existencias."""
    estado = obtener_estado_alerta()
    estado.activa = True
    estado.nivel = NivelEstadoAlerta.ALERTA_ROJA
    estado.motivo = motivo.strip() or "Simulación de Alerta Roja activa."
    estado.actualizado_por = (
        usuario if getattr(usuario, "is_authenticated", False) else None
    )
    estado.save()

    if bloquear_kits:
        for kit in Kit.objects.select_for_update().all():
            kit.bloqueado_alerta = True
            kit.save(update_fields=["bloqueado_alerta", "actualizado_en"])

    detalle = (
        f"Alerta Roja simulada ACTIVADA. Motivo: {estado.motivo}. "
        f"Bloqueo masivo de kits={'Sí' if bloquear_kits else 'No'}."
    )
    RegistroInventario.objects.create(
        kit=None,
        usuario=estado.actualizado_por,
        accion="ACTIVAR_ALERTA_ROJA",
        detalle=detalle,
    )
    registrar_advertencia(detalle)
    return estado


@transaction.atomic
def desactivar_alerta_roja_simulada(
    desbloquear_kits: bool = True,
    usuario=None,
) -> EstadoAlerta:
    """Desactiva la Alerta Roja simulada y restablece la disponibilidad normal."""
    estado = obtener_estado_alerta()
    estado.activa = False
    estado.nivel = NivelEstadoAlerta.NORMAL
    estado.motivo = "Operación normalizada tras simulación."
    estado.actualizado_por = (
        usuario if getattr(usuario, "is_authenticated", False) else None
    )
    estado.save()

    if desbloquear_kits:
        for kit in Kit.objects.select_for_update().all():
            kit.bloqueado_alerta = False
            kit.save(update_fields=["bloqueado_alerta", "actualizado_en"])

    detalle = "Alerta Roja simulada DESACTIVADA. Catálogo restablecido."
    RegistroInventario.objects.create(
        kit=None,
        usuario=estado.actualizado_por,
        accion="DESACTIVAR_ALERTA_ROJA",
        detalle=detalle,
    )
    registrar_info(detalle)
    return estado
