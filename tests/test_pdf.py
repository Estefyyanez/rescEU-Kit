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
