"""Modelos de cálculos familiares 72h y pedidos simulados."""

from django.conf import settings
from django.db import models

from app.models.catalogo import Kit


class EstadoPedido(models.TextChoices):
    """Estados posibles de un pedido simulado."""

    CONFIRMADO = "CONFIRMADO", "Confirmado (simulación)"
    CANCELADO = "CANCELADO", "Cancelado"


class CalculoResiliencia(models.Model):
    """Historial de cálculos de necesidades de agua y calorías para 72 horas."""

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="calculos_72h",
        verbose_name="Usuario",
    )
    adultos = models.PositiveIntegerField("Adultos", default=1)
    ninos = models.PositiveIntegerField("Niños", default=0)
    mayores = models.PositiveIntegerField("Personas mayores", default=0)
    total_personas = models.PositiveIntegerField("Total de personas")
    litros_agua_72h = models.PositiveIntegerField("Litros de agua (72h)")
    calorias_kcal_72h = models.PositiveIntegerField("Calorías totales (72h)")
    creado_en = models.DateTimeField("Fecha de cálculo", auto_now_add=True)

    class Meta:
        app_label = "app"
        ordering = ["-creado_en"]
        verbose_name = "Cálculo de resiliencia 72h"
        verbose_name_plural = "Cálculos de resiliencia 72h"

    def __str__(self) -> str:
        return (
            f"{self.total_personas} personas — "
            f"{self.litros_agua_72h} L / {self.calorias_kcal_72h} kcal"
        )


class Pedido(models.Model):
    """Pedido simulado con datos de contacto cifrados en reposo (RGPD)."""

    codigo_pedido = models.CharField(
        "Código de pedido",
        max_length=24,
        unique=True,
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pedidos",
        verbose_name="Usuario",
    )
    estado = models.CharField(
        "Estado",
        max_length=20,
        choices=EstadoPedido.choices,
        default=EstadoPedido.CONFIRMADO,
    )
    total = models.DecimalField(
        "Importe total simulado (€)",
        max_digits=10,
        decimal_places=2,
    )
    adultos = models.PositiveIntegerField("Adultos", default=1)
    ninos = models.PositiveIntegerField("Niños", default=0)
    mayores = models.PositiveIntegerField("Personas mayores", default=0)
    agua_72h_litros = models.PositiveIntegerField(
        "Agua 72h (litros)",
        default=9,
    )
    calorias_72h_kcal = models.PositiveIntegerField(
        "Calorías 72h (kcal)",
        default=6000,
    )
    checklist_json = models.JSONField(
        "Checklist de preparación",
        default=list,
    )
    nombre_contacto_cifrado = models.TextField(
        "Nombre cifrado",
        blank=True,
    )
    telefono_cifrado = models.TextField(
        "Teléfono cifrado",
        blank=True,
    )
    direccion_cifrada = models.TextField(
        "Dirección cifrada",
        blank=True,
    )
    codigo_postal = models.CharField(
        "Código postal orientativo",
        max_length=12,
        blank=True,
    )
    creado_en = models.DateTimeField("Fecha de confirmación", auto_now_add=True)

    class Meta:
        app_label = "app"
        ordering = ["-creado_en"]
        verbose_name = "Pedido simulado"
        verbose_name_plural = "Pedidos simulados"

    def __str__(self) -> str:
        return f"{self.codigo_pedido} — {self.total} €"

    @property
    def total_personas(self) -> int:
        """Devuelve el número total de integrantes de la ficha familiar."""
        return self.adultos + self.ninos + self.mayores


class LineaPedido(models.Model):
    """Línea individual de un kit dentro de un pedido simulado."""

    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name="lineas",
        verbose_name="Pedido",
    )
    kit = models.ForeignKey(
        Kit,
        on_delete=models.PROTECT,
        related_name="lineas_pedido",
        verbose_name="Kit",
    )
    cantidad = models.PositiveIntegerField("Cantidad")
    precio_unitario = models.DecimalField(
        "Precio unitario (€)",
        max_digits=8,
        decimal_places=2,
    )
    subtotal = models.DecimalField(
        "Subtotal (€)",
        max_digits=10,
        decimal_places=2,
    )

    class Meta:
        app_label = "app"
        verbose_name = "Línea de pedido"
        verbose_name_plural = "Líneas de pedido"

    def __str__(self) -> str:
        return f"{self.cantidad}x {self.kit.nombre}"
