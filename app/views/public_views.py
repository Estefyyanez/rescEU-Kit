"""Vistas públicas, calculadora 72h y módulos educativos de rescEU-Kit."""

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from app.exceptions import CantidadInvalidaError
from app.forms import Calculadora72hForm
from app.models import Kit
from app.services import (
    ELEMENTOS_CHECKLIST_BASE,
    calcular_necesidades_72h,
    guardar_calculo_si_autenticado,
    recomendar_kits_para_calculo,
)


def home_view(request: HttpRequest) -> HttpResponse:
    """Renderiza la página principal de rescEU-Kit."""
    kits_destacados = Kit.objects.all()[:4]
    return render(
        request,
        "app/home.html",
        {"kits_destacados": kits_destacados},
    )


def calculadora_view(request: HttpRequest) -> HttpResponse:
    """Calculadora interactiva de necesidades de agua y calorías para 72h (RF-01)."""
    resultado = None
    recomendaciones = []
    guardado_en_ficha = False

    datos_sesion = request.session.get("calculo_72h")
    initial_data = (
        {
            "adultos": datos_sesion.get("adultos", 2),
            "ninos": datos_sesion.get("ninos", 1),
            "mayores": datos_sesion.get("mayores", 1),
        }
        if isinstance(datos_sesion, dict)
        else {"adultos": 2, "ninos": 1, "mayores": 1}
    )

    if request.method == "POST":
        form = Calculadora72hForm(request.POST)
        if form.is_valid():
            try:
                resultado = calcular_necesidades_72h(
                    adultos=form.cleaned_data["adultos"],
                    ninos=form.cleaned_data["ninos"],
                    mayores=form.cleaned_data["mayores"],
                )
                recomendaciones = recomendar_kits_para_calculo(resultado)

                if "guardar_ficha" in request.POST or True:
                    request.session["calculo_72h"] = {
                        "adultos": resultado.adultos,
                        "ninos": resultado.ninos,
                        "mayores": resultado.mayores,
                        "total_personas": resultado.total_personas,
                        "litros_agua_total": resultado.litros_agua_total,
                        "calorias_totales": resultado.calorias_totales,
                    }
                    request.session.modified = True
                    if "guardar_ficha" in request.POST:
                        guardar_calculo_si_autenticado(request.user, resultado)
                        guardado_en_ficha = True
                        messages.success(
                            request,
                            "Cálculo incorporado a tu ficha familiar para el pedido y PDF.",
                        )
            except CantidadInvalidaError as exc:
                messages.error(request, str(exc))
        else:
            messages.error(
                request,
                (
                    "Revisa los valores introducidos: deben ser números enteros "
                    "no negativos y sumar al menos 1 persona."
                ),
            )
    else:
        form = Calculadora72hForm(initial=initial_data)
        resultado = calcular_necesidades_72h(
            adultos=initial_data["adultos"],
            ninos=initial_data["ninos"],
            mayores=initial_data["mayores"],
        )
        recomendaciones = recomendar_kits_para_calculo(resultado)

    return render(
        request,
        "app/calculadora.html",
        {
            "form": form,
            "resultado": resultado,
            "recomendaciones": recomendaciones,
            "guardado_en_ficha": guardado_en_ficha,
        },
    )


def centro_educativo_view(request: HttpRequest) -> HttpResponse:
    """Centro educativo con guías generales sobre emergencias (EXTRA 3)."""
    return render(request, "app/centro_educativo.html")


def test_preparacion_view(request: HttpRequest) -> HttpResponse:
    """Cuestionario orientativo de preparación familiar (EXTRA 1)."""
    return render(request, "app/test_preparacion.html")


def checklist_view(request: HttpRequest) -> HttpResponse:
    """Checklist interactivo imprimible e integrable en el PDF (EXTRA 2)."""
    if request.method == "POST":
        seleccionados = request.POST.getlist("elementos")
        claves_validas = {clave for clave, _ in ELEMENTOS_CHECKLIST_BASE}
        filtrados = [c for c in seleccionados if c in claves_validas]
        request.session["checklist_72h"] = filtrados
        request.session.modified = True
        messages.success(
            request,
            "Checklist guardada. Se incluirá automáticamente en tu Ficha PDF.",
        )
        return redirect("checklist")

    marcados = set(request.session.get("checklist_72h", []))
    return render(
        request,
        "app/checklist.html",
        {
            "elementos_checklist": ELEMENTOS_CHECKLIST_BASE,
            "marcados": marcados,
        },
    )


def error_404_view(request: HttpRequest, exception=None) -> HttpResponse:
    """Página personalizada para recurso no encontrado."""
    return render(request, "app/errores/404.html", status=404)


def error_500_view(request: HttpRequest) -> HttpResponse:
    """Página personalizada segura para error interno del servidor."""
    return render(request, "app/errores/500.html", status=500)
