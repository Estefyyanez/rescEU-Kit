"""Vistas de autenticación estándar y área de usuario (EXTRA 4)."""

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from app.forms import RegistroUsuarioForm
from app.models import CalculoResiliencia, Pedido


def registro_view(request: HttpRequest) -> HttpResponse:
    """Registra una nueva cuenta de usuario con el sistema oficial de Django."""
    if request.user.is_authenticated:
        return redirect("perfil")

    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(
                request,
                "Cuenta creada correctamente. Ya puedes guardar tus cálculos y pedidos.",
            )
            return redirect("perfil")
    else:
        form = RegistroUsuarioForm()

    return render(request, "app/cuenta/registro.html", {"form": form})


@login_required
def perfil_view(request: HttpRequest) -> HttpResponse:
    """Muestra el perfil, historial de pedidos simulados y cálculos 72h."""
    pedidos = Pedido.objects.filter(usuario=request.user).prefetch_related("lineas__kit")
    calculos = CalculoResiliencia.objects.filter(usuario=request.user)[:10]
    return render(
        request,
        "app/cuenta/perfil.html",
        {"pedidos": pedidos, "calculos": calculos},
    )


@login_required
@require_POST
def eliminar_datos_usuario_view(request: HttpRequest) -> HttpResponse:
    """Permite al usuario borrar su historial de cálculos y datos de contacto."""
    CalculoResiliencia.objects.filter(usuario=request.user).delete()
    Pedido.objects.filter(usuario=request.user).update(
        nombre_contacto_cifrado="",
        telefono_cifrado="",
        direccion_cifrada="",
        codigo_postal="",
    )
    messages.info(
        request,
        (
            "Se han eliminado tus cálculos guardados y los datos personales "
            "cifrados de tus pedidos de prueba."
        ),
    )
    return redirect("perfil")
