"""Vistas del carrito, checkout simulado y descarga de ficha PDF (RF-03, RF-05)."""

from django.contrib import messages
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from app.exceptions import CantidadInvalidaError, RescEUError
from app.forms import CheckoutSimuladoForm
from app.models import Pedido
from app.services import (
    actualizar_cantidad_carrito,
    agregar_al_carrito,
    confirmar_pedido_simulado,
    eliminar_del_carrito,
    generar_ficha_resiliencia_pdf,
    obtener_items_para_pedido,
    obtener_resumen_carrito,
    vaciar_carrito,
)


def _puede_ver_pedido(request: HttpRequest, pedido: Pedido) -> bool:
    """Comprueba que el usuario o su sesión tengan permiso sobre el pedido."""
    if request.user.is_authenticated:
        if request.user.is_staff or pedido.usuario_id == request.user.id:
            return True
    pedidos_sesion = request.session.get("pedidos_sesion", [])
    return pedido.codigo_pedido in pedidos_sesion


def carrito_view(request: HttpRequest) -> HttpResponse:
    """Muestra el contenido actual del carrito simulado."""
    resumen = obtener_resumen_carrito(request.session)
    return render(request, "app/carrito.html", {"resumen": resumen})


@require_POST
def agregar_carrito_view(request: HttpRequest, kit_id: int) -> HttpResponse:
    """Añade unidades de un kit al carrito validando stock real."""
    try:
        cantidad = int(request.POST.get("cantidad", "1"))
        agregar_al_carrito(request.session, kit_id, cantidad)
        messages.success(request, "Kit añadido correctamente al carrito simulado.")
    except ValueError:
        messages.error(request, "La cantidad indicada no es válida.")
    except RescEUError as exc:
        messages.error(request, str(exc))

    siguiente = request.POST.get("next") or request.META.get("HTTP_REFERER")
    if siguiente and siguiente.startswith("/"):
        return redirect(siguiente)
    return redirect("carrito")


@require_POST
def actualizar_carrito_view(request: HttpRequest, kit_id: int) -> HttpResponse:
    """Actualiza la cantidad de un kit en el carrito."""
    try:
        cantidad = int(request.POST.get("cantidad", "1"))
        actualizar_cantidad_carrito(request.session, kit_id, cantidad)
        messages.success(request, "Cantidad actualizada en el carrito.")
    except ValueError:
        messages.error(request, "Introduce una cantidad numérica válida.")
    except RescEUError as exc:
        messages.error(request, str(exc))
    return redirect("carrito")


@require_POST
def eliminar_carrito_view(request: HttpRequest, kit_id: int) -> HttpResponse:
    """Elimina un kit del carrito."""
    eliminar_del_carrito(request.session, kit_id)
    messages.info(request, "Producto eliminado del carrito.")
    return redirect("carrito")


def checkout_view(request: HttpRequest) -> HttpResponse:
    """Procesa el checkout simulado mediante transacción ACID (RF-03, RNF-03)."""
    resumen = obtener_resumen_carrito(request.session)
    if not resumen["items"]:
        messages.warning(
            request,
            "Tu carrito está vacío. Añade al menos un kit antes de continuar.",
        )
        return redirect("catalogo")

    calculo_sesion = request.session.get("calculo_72h")
    checklist_sesion = request.session.get("checklist_72h", [])

    if request.method == "POST":
        form = CheckoutSimuladoForm(request.POST)
        if form.is_valid():
            items_solicitados = obtener_items_para_pedido(request.session)
            try:
                pedido = confirmar_pedido_simulado(
                    items_solicitados=items_solicitados,
                    datos_contacto={
                        "nombre": form.cleaned_data["nombre"],
                        "telefono": form.cleaned_data["telefono"],
                        "direccion": form.cleaned_data["direccion"],
                        "codigo_postal": form.cleaned_data["codigo_postal"],
                    },
                    resumen_calculo=calculo_sesion,
                    checklist=checklist_sesion,
                    usuario=request.user,
                )
            except (CantidadInvalidaError, RescEUError) as exc:
                messages.error(request, str(exc))
                return redirect("carrito")

            vaciar_carrito(request.session)
            pedidos_sesion = request.session.get("pedidos_sesion", [])
            pedidos_sesion.append(pedido.codigo_pedido)
            request.session["pedidos_sesion"] = pedidos_sesion[-15:]
            request.session.modified = True

            messages.success(
                request,
                f"Pedido simulado {pedido.codigo_pedido} confirmado correctamente.",
            )
            return redirect("pedido_confirmado", codigo_pedido=pedido.codigo_pedido)
    else:
        form = CheckoutSimuladoForm()

    return render(
        request,
        "app/checkout.html",
        {
            "form": form,
            "resumen": resumen,
            "calculo_sesion": calculo_sesion,
        },
    )


def pedido_confirmado_view(request: HttpRequest, codigo_pedido: str) -> HttpResponse:
    """Muestra el resumen del pedido simulado y el acceso directo al PDF."""
    pedido = get_object_or_404(Pedido, codigo_pedido=codigo_pedido)
    if not _puede_ver_pedido(request, pedido):
        raise Http404("Pedido no encontrado en esta sesión.")

    lineas = pedido.lineas.select_related("kit").all()
    return render(
        request,
        "app/pedido_confirmado.html",
        {"pedido": pedido, "lineas": lineas},
    )


def descargar_pdf_view(request: HttpRequest, codigo_pedido: str) -> HttpResponse:
    """Genera y descarga en formato PDF la Ficha de Resiliencia 72h (RF-05)."""
    pedido = get_object_or_404(Pedido, codigo_pedido=codigo_pedido)
    if not _puede_ver_pedido(request, pedido):
        raise Http404("Ficha no disponible en esta sesión.")

    pdf_bytes = generar_ficha_resiliencia_pdf(pedido)
    respuesta = HttpResponse(pdf_bytes, content_type="application/pdf")
    respuesta["Content-Disposition"] = (
        f'attachment; filename="ficha_resiliencia_72h_{pedido.codigo_pedido}.pdf"'
    )
    return respuesta
