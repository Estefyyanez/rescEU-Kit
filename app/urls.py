"""Mapa de rutas URL de la aplicación rescEU-Kit."""

from django.contrib.auth import views as auth_views
from django.urls import path

from app.views import (
    admin_panel_views,
    carrito_views,
    catalogo_views,
    cuenta_views,
    public_views,
)

urlpatterns = [
    # Páginas públicas y educativas
    path("", public_views.home_view, name="home"),
    path("calculadora/", public_views.calculadora_view, name="calculadora"),
    path("centro-educativo/", public_views.centro_educativo_view, name="centro_educativo"),
    path("test-preparacion/", public_views.test_preparacion_view, name="test_preparacion"),
    path("checklist/", public_views.checklist_view, name="checklist"),
    # Catálogo y comparador
    path("catalogo/", catalogo_views.catalogo_view, name="catalogo"),
    path("catalogo/<int:kit_id>/", catalogo_views.kit_detalle_view, name="kit_detalle"),
    path("comparador/", catalogo_views.comparador_view, name="comparador"),
    # Carrito, checkout simulado y descarga PDF
    path("carrito/", carrito_views.carrito_view, name="carrito"),
    path(
        "carrito/agregar/<int:kit_id>/",
        carrito_views.agregar_carrito_view,
        name="agregar_carrito",
    ),
    path(
        "carrito/actualizar/<int:kit_id>/",
        carrito_views.actualizar_carrito_view,
        name="actualizar_carrito",
    ),
    path(
        "carrito/eliminar/<int:kit_id>/",
        carrito_views.eliminar_carrito_view,
        name="eliminar_carrito",
    ),
    path("checkout/", carrito_views.checkout_view, name="checkout"),
    path(
        "pedido/<str:codigo_pedido>/",
        carrito_views.pedido_confirmado_view,
        name="pedido_confirmado",
    ),
    path(
        "pedido/<str:codigo_pedido>/pdf/",
        carrito_views.descargar_pdf_view,
        name="descargar_pdf",
    ),
    # Panel administrativo de Alerta Roja simulada
    path("panel-alerta/", admin_panel_views.panel_alerta_view, name="panel_alerta"),
    path(
        "panel-alerta/reservar/<int:kit_id>/",
        admin_panel_views.reservar_stock_view,
        name="reservar_stock",
    ),
    path(
        "panel-alerta/stock/<int:kit_id>/",
        admin_panel_views.ajustar_stock_view,
        name="ajustar_stock",
    ),
    path(
        "panel-alerta/bloqueo/<int:kit_id>/",
        admin_panel_views.alternar_bloqueo_kit_view,
        name="alternar_bloqueo_kit",
    ),
    path(
        "panel-alerta/alerta/",
        admin_panel_views.toggle_alerta_roja_view,
        name="toggle_alerta_roja",
    ),
    # Área de usuario
    path("cuenta/registro/", cuenta_views.registro_view, name="registro"),
    path(
        "cuenta/entrar/",
        auth_views.LoginView.as_view(template_name="app/cuenta/login.html"),
        name="login",
    ),
    path("cuenta/salir/", auth_views.LogoutView.as_view(), name="logout"),
    path("cuenta/perfil/", cuenta_views.perfil_view, name="perfil"),
    path(
        "cuenta/eliminar-datos/",
        cuenta_views.eliminar_datos_usuario_view,
        name="eliminar_datos_usuario",
    ),
]
