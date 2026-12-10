"""Modelos para el panel de Alerta Roja simulada y auditoría de inventario."""

from django.conf import settings
from django.db import models

from app.models.catalogo import Kit


class NivelEstadoAlerta(models.TextChoices):
    """Niveles operativos simulados del panel administrativo."""

    NORMAL = "NORMAL", "Normal"
    PRECAUCION = "PRECAUCION", "Precaución"
    ALERTA_ROJA = "ALERTA_ROJA", "Alerta Roja Simulada"


class EstadoAlerta(models.Model):
    """Estado global simulado de Alerta Roja de Protección Civil."""

    activa = models.BooleanField("Alerta roja activa", default=False)
    nivel = models.CharField(
        "Nivel operativo",
        max_length=20,
        choices=NivelEstadoAlerta.choices,
        default=NivelEstadoAlerta.NORMAL,
    )
    motivo = models.CharField(
        "Motivo de la simulación",
        max_length=240,
        blank=True,
    )
    actualizado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Actualizado por",
    )
    actualizado_en = models.DateTimeField("Última actualización", auto_now=True)

    class Meta:
        app_label = "app"
        verbose_name = "Estado de alerta simulada"
        verbose_name_plural = "Estados de alerta simulada"

    def __str__(self) -> str:
        estado = "ACTIVA" if self.activa else "INACTIVA"
        return f"Alerta Roja Simulada ({estado})"


class RegistroInventario(models.Model):
    """Auditoría de acciones administrativas sobre stock y alertas."""

    kit = models.ForeignKey(
        Kit,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="registros_inventario",
        verbose_name="Kit",
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Administrador",
    )
    accion = models.CharField("Acción", max_length=60)
    detalle = models.TextField("Detalle de la operación")
    creado_en = models.DateTimeField("Fecha y hora", auto_now_add=True)

    class Meta:
        app_label = "app"
        ordering = ["-creado_en"]
        verbose_name = "Registro de inventario"
        verbose_name_plural = "Registros de inventario"

    def __str__(self) -> str:
        return f"[{self.creado_en:%Y-%m-%d %H:%M}] {self.accion}"
