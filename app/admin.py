"""Registro de modelos en el Django Admin oficial."""

from django.contrib import admin

from app.models import (
    CalculoResiliencia,
    EstadoAlerta,
    Kit,
    LineaPedido,
    Pedido,
    RegistroInventario,
)


@admin.register(Kit)
class KitAdmin(admin.ModelAdmin):
    """Configuración del catálogo de kits en Django Admin."""

    list_display = (
        "sku",
        "nombre",
        "categoria",
        "precio",
        "stock_total",
        "stock_reservado",
        "stock_disponible",
        "bloqueado_alerta",
    )
    list_filter = ("categoria", "bloqueado_alerta")
    search_fields = ("sku", "nombre", "descripcion")


class LineaPedidoInline(admin.TabularInline):
    """Líneas de pedido visibles dentro del detalle de pedido."""

    model = LineaPedido
    extra = 0
    readonly_fields = ("kit", "cantidad", "precio_unitario", "subtotal")


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    """Configuración de pedidos simulados en Django Admin."""

    list_display = (
        "codigo_pedido",
        "estado",
        "total",
        "total_personas",
        "creado_en",
    )
    list_filter = ("estado", "creado_en")
    search_fields = ("codigo_pedido",)
    readonly_fields = (
        "codigo_pedido",
        "nombre_contacto_cifrado",
        "telefono_cifrado",
        "direccion_cifrada",
        "creado_en",
    )
    inlines = [LineaPedidoInline]


@admin.register(EstadoAlerta)
class EstadoAlertaAdmin(admin.ModelAdmin):
    """Estado de la alerta roja simulada en Django Admin."""

    list_display = ("activa", "nivel", "motivo", "actualizado_en")


@admin.register(RegistroInventario)
class RegistroInventarioAdmin(admin.ModelAdmin):
    """Auditoría de cambios de stock en Django Admin."""

    list_display = ("creado_en", "accion", "kit", "usuario")
    list_filter = ("accion", "creado_en")
    readonly_fields = ("creado_en", "accion", "kit", "usuario", "detalle")


@admin.register(CalculoResiliencia)
class CalculoResilienciaAdmin(admin.ModelAdmin):
    """Historial de cálculos 72h en Django Admin."""

    list_display = (
        "creado_en",
        "total_personas",
        "litros_agua_72h",
        "calorias_kcal_72h",
        "usuario",
    )
