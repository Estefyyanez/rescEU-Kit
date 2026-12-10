"""Pruebas del catálogo segmentado y cálculo de disponibilidad (RF-02)."""

from django.core.management import call_command

from app.models import CategoriaKit, Kit
from app.services import listar_kits


def test_catalogo_cuatro_categorias_y_seed_idempotente(db) -> None:
    """Ejecutar seed_kits varias veces mantiene exactamente las 4 categorías."""
    call_command("seed_kits")
    call_command("seed_kits")
    kits = Kit.objects.all()
    assert kits.count() == 4
    categorias_presentes = {kit.categoria for kit in kits}
    assert categorias_presentes == set(CategoriaKit.values)


def test_producto_con_stock_disponible(kits_demo) -> None:
    """El stock disponible descuenta correctamente las unidades reservadas."""
    kit = kits_demo[CategoriaKit.FAMILIAR]
    assert kit.stock_total == 25
    assert kit.stock_reservado == 5
    assert kit.stock_disponible == 20
    assert kit.estado_disponibilidad == "disponible"


def test_producto_sin_stock_disponible(kits_demo) -> None:
    """Si todo el stock está reservado o en 0, el stock disponible es 0."""
    kit = kits_demo[CategoriaKit.TRAUMA]
    kit.stock_reservado = kit.stock_total
    kit.save()
    assert kit.stock_disponible == 0
    assert kit.estado_disponibilidad == "agotado"


def test_filtros_catalogo_categoria_y_busqueda(client, kits_demo) -> None:
    """Los filtros por categoría y búsqueda textual devuelven resultados coherentes."""
    kits_trauma = listar_kits(categoria=CategoriaKit.TRAUMA)
    assert kits_trauma.count() == 1
    assert kits_trauma.first().categoria == CategoriaKit.TRAUMA

    respuesta = client.get("/catalogo/", {"q": "Blackout"})
    assert respuesta.status_code == 200
    assert "Kit Blackout Energético" in respuesta.content.decode("utf-8")
