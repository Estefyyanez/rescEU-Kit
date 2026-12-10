"""Vistas protegidas del panel administrativo de Alerta Roja simulada (RF-04)."""

from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Sum
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from app.exceptions import RescEUError
from app.models import Kit, RegistroInventario
from app.services import (
    activar_alerta_roja_simulada,
    actualizar_stock_total,
    alternar_bloqueo_kit,
    desactivar_alerta_roja_simulada,
    obtener_estado_alerta,
    reservar_stock_proteccion_civil,
)


def _staff_requerido(view_func):
    """Exige usuario autenticado con permisos de administrador (is_staff)."""

    @login_required
    @wraps(view_func)
    def _wrapped(request: HttpRequest, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied(
                "Acceso restringido a administradores autorizados."
            )
        return view_func(request, *args, **kwargs)

    return _wrapped


@_staff_requerido
def panel_alerta_view(request: HttpRequest) -> HttpResponse:
    """Panel visual de gestión de inventario y Alerta Roja simulada."""
    kits = Kit.objects.all()
    estado_alerta = obtener_estado_alerta()
    registros = RegistroInventario.objects.select_related("kit", "usuario")[:20]

    agregados = kits.aggregate(
        total_unidades=Sum("stock_total"),
        total_reservadas=Sum("stock_reservado"),
    )
    total_unidades = agregados["total_unidades"] or 0
    total_reservadas = agregados["total_reservadas"] or 0
    total_disponibles = max(0, total_unidades - total_reservadas)
    kits_stock_bajo = sum(1 for k in kits if k.tiene_stock_bajo or k.stock_disponible == 0)

    return render(
        request,
        "app/panel_alerta.html",
        {
            "kits": kits,
            "estado_alerta": estado_alerta,
            "registros": registros,
            "total_unidades": total_unidades,
            "total_reservadas": total_reservadas,
            "total_disponibles": total_disponibles,
            "kits_stock_bajo": kits_stock_bajo,
        },
    )


@_staff_requerido
@require_POST
def reservar_stock_view(request: HttpRequest, kit_id: int) -> HttpResponse:
    """Reserva o ajusta unidades reservadas para Protección Civil (simulación)."""
    try:
        cantidad = int(request.POST.get("stock_reservado", "0"))
        kit = reservar_stock_proteccion_civil(kit_id, cantidad, usuario=request.user)
        messages.success(
            request,
            f"Reserva actualizada para '{kit.nombre}': {kit.stock_reservado} unidades reservadas.",
        )
    except ValueError:
        messages.error(request, "Introduce un número entero válido para la reserva.")
    except RescEUError as exc:
        messages.error(request, str(exc))
    return redirect("panel_alerta")


@_staff_requerido
@require_POST
def ajustar_stock_view(request: HttpRequest, kit_id: int) -> HttpResponse:
    """Actualiza el stock físico total de un kit."""
    try:
        nuevo_total = int(request.POST.get("stock_total", "0"))
        kit = actualizar_stock_total(kit_id, nuevo_total, usuario=request.user)
        messages.success(
            request,
            f"Stock total de '{kit.nombre}' actualizado a {kit.stock_total} unidades.",
        )
    except ValueError:
        messages.error(request, "Introduce un número entero válido para el stock total.")
    except RescEUError as exc:
        messages.error(request, str(exc))
    return redirect("panel_alerta")


@_staff_requerido
@require_POST
def alternar_bloqueo_kit_view(request: HttpRequest, kit_id: int) -> HttpResponse:
    """Bloquea o desbloquea un kit individual para venta civil."""
    bloquear = request.POST.get("accion") == "bloquear"
    try:
        kit = alternar_bloqueo_kit(kit_id, bloquear=bloquear, usuario=request.user)
        estado_txt = "bloqueado" if kit.bloqueado_alerta else "desbloqueado"
        messages.warning(request, f"Kit '{kit.nombre}' {estado_txt}.")
    except RescEUError as exc:
        messages.error(request, str(exc))
    return redirect("panel_alerta")


@_staff_requerido
@require_POST
def toggle_alerta_roja_view(request: HttpRequest) -> HttpResponse:
    """Activa o desactiva el modo global de Alerta Roja simulada."""
    accion = request.POST.get("accion")
    motivo = request.POST.get("motivo", "")
    if accion == "activar":
        bloquear_todos = request.POST.get("bloquear_todos") == "1"
        activar_alerta_roja_simulada(
            motivo=motivo,
            bloquear_kits=bloquear_todos,
            usuario=request.user,
        )
        messages.warning(
            request,
            "Alerta Roja simulada ACTIVADA en la plataforma académica.",
        )
    else:
        desbloquear_todos = request.POST.get("desbloquear_todos", "1") == "1"
        desactivar_alerta_roja_simulada(
            desbloquear_kits=desbloquear_todos,
            usuario=request.user,
        )
        messages.success(
            request,
            "Alerta Roja simulada DESACTIVADA. Disponibilidad restablecida.",
        )
    return redirect("panel_alerta")
