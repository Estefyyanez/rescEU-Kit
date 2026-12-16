"""Pruebas de generación y descarga de la Ficha de Resiliencia PDF (RF-05)."""

from app.models import CategoriaKit
from app.services import confirmar_pedido_simulado, generar_ficha_resiliencia_pdf


def test_generacion_valida_pdf_reportlab(kits_demo) -> None:
    """Genera un documento PDF binario válido con ReportLab."""
    kit = kits_demo[CategoriaKit.FAMILIAR]
    pedido = confirmar_pedido_simulado(
        items_solicitados={kit.id: 1},
        resumen_calculo={
            "adultos": 2,
            "ninos": 1,
            "mayores": 1,
            "litros_agua_total": 36,
            "calorias_totales": 24000,
        },
        checklist=["agua", "linterna", "botiquin"],
    )

    pdf_bytes = generar_ficha_resiliencia_pdf(pedido)
    assert isinstance(pdf_bytes, bytes)
    assert pdf_bytes.startswith(b"%PDF")
    assert len(pdf_bytes) > 1500


def test_descarga_pdf_en_vista_protegida_por_sesion(
    client,
    kits_demo,
    usuario_ciudadano,
) -> None:
    """El propietario del pedido puede descargar el PDF y otra sesión recibe 404."""
    kit = kits_demo[CategoriaKit.GOBAG]
    client.force_login(usuario_ciudadano)
    pedido = confirmar_pedido_simulado(
        items_solicitados={kit.id: 1},
        usuario=usuario_ciudadano,
    )

    resp_ok = client.get(f"/pedido/{pedido.codigo_pedido}/pdf/")
    assert resp_ok.status_code == 200
    assert resp_ok["Content-Type"] == "application/pdf"
    assert resp_ok.content.startswith(b"%PDF")

    client.logout()
    resp_ajeno = client.get(f"/pedido/{pedido.codigo_pedido}/pdf/")
    assert resp_ajeno.status_code == 404


def test_flujo_completo_checkout_web_y_descarga_pdf(client, kits_demo) -> None:
    """Flujo web completo: carrito -> checkout -> confirmación -> descarga PDF."""
    kit = kits_demo[CategoriaKit.FAMILIAR]
    stock_inicial = kit.stock_total

    resp_add = client.post(f"/carrito/agregar/{kit.id}/", {"cantidad": 1})
    assert resp_add.status_code == 302

    resp_checkout = client.post(
        "/checkout/",
        {
            "nombre": "Familia Prueba",
            "telefono": "600111222",
            "direccion": "Calle Falsa 123",
            "codigo_postal": "28001",
            "confirmar_simulacion": "on",
        },
        follow=True,
    )
    assert resp_checkout.status_code == 200
    pedido = resp_checkout.context["pedido"]
    assert pedido.codigo_pedido.startswith("RESCEU-")

    kit.refresh_from_db()
    assert kit.stock_total == stock_inicial - 1

    resp_pdf = client.get(f"/pedido/{pedido.codigo_pedido}/pdf/")
    assert resp_pdf.status_code == 200
    assert resp_pdf["Content-Type"] == "application/pdf"
    assert resp_pdf.content.startswith(b"%PDF")
