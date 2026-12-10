"""Modelos del catálogo de kits de emergencia."""

from django.db import models


class CategoriaKit(models.TextChoices):
    """Categorías obligatorias del catálogo de rescEU-Kit."""

    FAMILIAR = "FAMILIAR", "Kit 72h Familiar"
    TRAUMA = "TRAUMA", "Kit Médico/Trauma"
    BLACKOUT = "BLACKOUT", "Kit Blackout Energético"
    GOBAG = "GOBAG", 'Mochila de Evacuación Rápida "Go Bag"'


class Kit(models.Model):
    """Representa un kit de preparación para emergencias de 72 horas."""

    sku = models.CharField("Código SKU", max_length=32, unique=True)
    nombre = models.CharField("Nombre del kit", max_length=140)
    categoria = models.CharField(
        "Categoría",
        max_length=20,
        choices=CategoriaKit.choices,
        db_index=True,
    )
    descripcion = models.TextField("Descripción")
    contenido_orientativo = models.JSONField(
        "Contenido orientativo",
        default=list,
        help_text="Lista de artículos orientativos incluidos en el kit.",
    )
    imagen_static = models.CharField(
        "Ruta de imagen estática",
        max_length=120,
        default="app/img/kit_familiar.svg",
    )
    precio = models.DecimalField(
        "Precio simulado (€)",
        max_digits=8,
        decimal_places=2,
    )
    stock_total = models.PositiveIntegerField("Stock total", default=0)
    stock_reservado = models.PositiveIntegerField(
        "Stock reservado Protección Civil",
        default=0,
    )
    umbral_stock_bajo = models.PositiveIntegerField(
        "Umbral de stock bajo",
        default=5,
    )
    bloqueado_alerta = models.BooleanField(
        "Bloqueado por alerta roja",
        default=False,
    )
    personas_recomendadas = models.PositiveIntegerField(
        "Personas recomendadas",
        default=4,
    )
    peso_kg = models.DecimalField(
        "Peso aproximado (kg)",
        max_digits=5,
        decimal_places=2,
        default=4.50,
    )
    etiqueta = models.CharField("Etiqueta visual", max_length=40, blank=True)
    actualizado_en = models.DateTimeField("Última actualización", auto_now=True)

    class Meta:
        app_label = "app"
        ordering = ["categoria", "nombre"]
        verbose_name = "Kit de emergencia"
        verbose_name_plural = "Kits de emergencia"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(stock_reservado__lte=models.F("stock_total")),
                name="kit_reservado_no_supera_total",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.nombre} ({self.get_categoria_display()})"

    @property
    def stock_disponible(self) -> int:
        """Devuelve las unidades disponibles para compra simulada."""
        return max(0, self.stock_total - self.stock_reservado)

    @property
    def tiene_stock_bajo(self) -> bool:
        """Indica si el stock disponible está por debajo o igual al umbral."""
        return 0 < self.stock_disponible <= self.umbral_stock_bajo

    @property
    def estado_disponibilidad(self) -> str:
        """Devuelve una clave de estado visual para la interfaz."""
        if self.bloqueado_alerta:
            return "bloqueado"
        if self.stock_disponible == 0:
            return "agotado"
        if self.tiene_stock_bajo:
            return "bajo"
        return "disponible"
