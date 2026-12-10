"""Servicio de generación de la Ficha de Resiliencia Familiar en PDF (RF-05)."""

from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.models import Pedido

ELEMENTOS_CHECKLIST_BASE = [
    ("agua", "Agua potable embotellada (mínimo 3 L/persona/día para 72h)"),
    ("alimentacion", "Alimentos no perecederos y abrelatas manual"),
    ("linterna", "Linterna LED de mano o frontal"),
    ("radio", "Radio portátil AM/FM a pilas o dinamo"),
    ("pilas", "Pilas de repuesto y batería externa cargada"),
    ("botiquin", "Botiquín básico de primeros auxilios y medicación habitual"),
    ("documentos", "Copia de documentos importantes en funda estanca"),
    ("mochila", "Mochila de evacuación rápida preparada y accesible"),
]


def generar_ficha_resiliencia_pdf(pedido: Pedido) -> bytes:
    """Genera un documento PDF descargable válido con ReportLab para un pedido."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=1.8 * cm,
        leftMargin=1.8 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.6 * cm,
        title=f"Ficha de resiliencia familiar - {pedido.codigo_pedido}",
    )

    estilos = getSampleStyleSheet()
    azul_marino = colors.HexColor("#0F2942")
    verde_azulado = colors.HexColor("#0D7377")
    fondo_claro = colors.HexColor("#F1F5F9")
    borde_suave = colors.HexColor("#CBD5E1")
    fondo_aviso = colors.HexColor("#FEF3C7")

    estilo_titulo = ParagraphStyle(
        "RescEUTitulo",
        parent=estilos["Heading1"],
        fontSize=18,
        leading=22,
        textColor=azul_marino,
        spaceAfter=6,
    )
    estilo_subtitulo = ParagraphStyle(
        "RescEUSubtitulo",
        parent=estilos["Heading2"],
        fontSize=12,
        leading=16,
        textColor=verde_azulado,
        spaceBefore=12,
        spaceAfter=6,
    )
    estilo_normal = ParagraphStyle(
        "RescEUNormal",
        parent=estilos["Normal"],
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#1E293B"),
    )
    estilo_aviso = ParagraphStyle(
        "RescEUAviso",
        parent=estilos["Normal"],
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#78350F"),
    )

    elementos = []

    elementos.append(
        Paragraph("rescEU-Kit · Prepárate para las próximas 72 horas", estilo_normal)
    )
    elementos.append(
        Paragraph("Ficha de resiliencia familiar — 72 horas", estilo_titulo)
    )

    aviso_tabla = Table(
        [
            [
                Paragraph(
                    "<b>AVISO ACADÉMICO:</b> rescEU-Kit es un proyecto académico de "
                    "demostración (UF2406). Este documento es exclusivamente informativo "
                    "y orientativo; no constituye un servicio oficial de Protección Civil "
                    "ni de la Unión Europea, ni sustituye recomendaciones médicas "
                    "individualizadas.",
                    estilo_aviso,
                )
            ]
        ],
        colWidths=[17.4 * cm],
    )
    aviso_tabla.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), fondo_aviso),
                ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#D97706")),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    elementos.append(aviso_tabla)
    elementos.append(Spacer(1, 0.35 * cm))

    # Datos generales del hogar y cálculo 72h
    elementos.append(Paragraph("1. Resumen familiar y cálculo de 72 horas", estilo_subtitulo))
    fecha_str = pedido.creado_en.strftime("%d/%m/%Y %H:%M")
    datos_resumen = [
        ["Referencia de pedido simulado", pedido.codigo_pedido, "Fecha de generación", fecha_str],
        [
            "Integrantes de la familia",
            f"{pedido.total_personas} persona(s) "
            f"({pedido.adultos} adultos, {pedido.ninos} niños, {pedido.mayores} mayores)",
            "Horizonte planificado",
            "72 horas (3 días)",
        ],
        [
            "Agua potable recomendada",
            f"{pedido.agua_72h_litros} litros (3 L/persona/día × 3 días)",
            "Calorías totales estimadas",
            (
                f"{pedido.calorias_72h_kcal:,} kcal "
                "(2.000 kcal/persona/día × 3 días)"
            ).replace(",", "."),
        ],
    ]
    tabla_resumen = Table(datos_resumen, colWidths=[4.2 * cm, 5.2 * cm, 3.8 * cm, 4.2 * cm])
    tabla_resumen.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), fondo_claro),
                ("BACKGROUND", (2, 0), (2, -1), fondo_claro),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#0F172A")),
                ("GRID", (0, 0), (-1, -1), 0.5, borde_suave),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    elementos.append(tabla_resumen)

    # Kits seleccionados
    elementos.append(Paragraph("2. Kits seleccionados en la simulación", estilo_subtitulo))
    filas_kits = [["Kit", "Categoría", "Cantidad", "Precio unit.", "Subtotal"]]
    for linea in pedido.lineas.select_related("kit").all():
        filas_kits.append(
            [
                linea.kit.nombre,
                linea.kit.get_categoria_display(),
                str(linea.cantidad),
                f"{linea.precio_unitario:.2f} €",
                f"{linea.subtotal:.2f} €",
            ]
        )
    filas_kits.append(["", "", "", "TOTAL SIMULADO", f"{pedido.total:.2f} €"])

    tabla_kits = Table(filas_kits, colWidths=[5.8 * cm, 4.8 * cm, 2.0 * cm, 2.4 * cm, 2.4 * cm])
    tabla_kits.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), azul_marino),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (3, -1), (-1, -1), "Helvetica-Bold"),
                ("BACKGROUND", (3, -1), (-1, -1), fondo_claro),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("ALIGN", (2, 1), (-1, -1), "RIGHT"),
                ("GRID", (0, 0), (-1, -2), 0.5, borde_suave),
                ("BOX", (3, -1), (-1, -1), 0.75, azul_marino),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    elementos.append(tabla_kits)

    # Checklist de preparación
    elementos.append(Paragraph("3. Checklist de preparación familiar", estilo_subtitulo))
    marcados = set(pedido.checklist_json or [])
    filas_check = []
    for clave, etiqueta in ELEMENTOS_CHECKLIST_BASE:
        estado_marca = "[X] Preparado" if clave in marcados else "[ ] Pendiente"
        filas_check.append([estado_marca, etiqueta])

    tabla_check = Table(filas_check, colWidths=[3.4 * cm, 14.0 * cm])
    tabla_check.setStyle(
        TableStyle(
            [
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("TEXTCOLOR", (0, 0), (0, -1), verde_azulado),
                ("GRID", (0, 0), (-1, -1), 0.4, borde_suave),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    elementos.append(tabla_check)

    # Recomendaciones prudentes
    elementos.append(Paragraph("4. Recomendaciones generales y prudentes", estilo_subtitulo))
    recomendaciones = [
        "• Revisa cada 6 meses la caducidad del agua, alimentos y pilas almacenadas.",
        "• Acuerda con tu familia un punto de encuentro cercano y un contacto fuera de tu zona.",
        "• Mantén copias de documentación básica y medicación esencial en un lugar accesible.",
        (
            "• Ante cualquier emergencia real, sigue siempre las indicaciones de "
            "Protección Civil, 112 y autoridades competentes."
        ),
    ]
    for rec in recomendaciones:
        elementos.append(Paragraph(rec, estilo_normal))

    doc.build(elementos)
    return buffer.getvalue()
