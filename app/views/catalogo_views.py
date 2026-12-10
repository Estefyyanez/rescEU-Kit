"""Vistas del catálogo segmentado, detalle de kit y comparador (RF-02)."""

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from app.exceptions import ProductoNoDisponibleError
from app.models import CategoriaKit
from app.services import (
    calcular_necesidades_72h,
    listar_kits,
    obtener_kit_por_id,
    obtener_kits_para_comparador,
    obtener_kits_relacionados,
    recomendar_kits_para_calculo,
)


def catalogo_view(request: HttpRequest) -> HttpResponse:
    """Lista los kits con filtros por categoría, búsqueda y disponibilidad."""
    categoria = request.GET.get("categoria", "").strip()
    consulta = request.GET.get("q", "").strip()
    solo_disponibles = request.GET.get("disponibles") == "1"

    kits = listar_kits(
        categoria=categoria,
        consulta=consulta,
        solo_disponibles=solo_disponibles,
    )

    calculo_sesion = request.session.get("calculo_72h")
    skus_recomendados: set[str] = set()
    if isinstance(calculo_sesion, dict):
        try:
            res = calcular_necesidades_72h(
                calculo_sesion.get("adultos", 1),
                calculo_sesion.get("ninos", 0),
                calculo_sesion.get("mayores", 0),
            )
            skus_recomendados = {
                item["kit"].sku for item in recomendar_kits_para_calculo(res)
            }
        except Exception:
            skus_recomendados = set()

    return render(
        request,
        "app/catalogo.html",
        {
            "kits": kits,
            "categorias": CategoriaKit.choices,
            "categoria_activa": categoria,
            "consulta": consulta,
            "solo_disponibles": solo_disponibles,
            "skus_recomendados": skus_recomendados,
        },
    )


def kit_detalle_view(request: HttpRequest, kit_id: int) -> HttpResponse:
    """Muestra la ficha individual de un kit y productos relacionados."""
    try:
        kit = obtener_kit_por_id(kit_id)
    except ProductoNoDisponibleError as exc:
        messages.error(request, str(exc))
        return redirect("catalogo")

    relacionados = obtener_kits_relacionados(kit)
    return render(
        request,
        "app/kit_detalle.html",
        {"kit": kit, "relacionados": relacionados},
    )


def comparador_view(request: HttpRequest) -> HttpResponse:
    """Comparador sencillo lado a lado de los kits disponibles."""
    ids_raw = request.GET.getlist("kit")
    kit_ids = []
    for raw in ids_raw:
        if raw.isdigit():
            kit_ids.append(int(raw))

    kits = obtener_kits_para_comparador(kit_ids or None)
    return render(
        request,
        "app/comparador.html",
        {"kits": kits, "todos_los_kits": obtener_kits_para_comparador(None)},
    )
