"""Servicio de generación de la Ficha de preparación familiar en PDF (RF-05)."""

from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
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
        title=f"Ficha de preparación familiar - {pedido.codigo_pedido}",
    )

    estilos = getSampleStyleSheet()
    azul_marino = colors.HexColor("#0F2942")
    verde_azulado = colors.HexColor("#0D7377")
    fondo_claro = colors.HexColor("#F1F5F9")
    borde_suave = colors.HexColor("#CBD5E1")
    fondo_aviso = colors.HexColor("#FEF3C7")

    estilo_marca = ParagraphStyle(
        "RescEUMarca",
        parent=estilos["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=13,
        textColor=verde_azulado,
        spaceAfter=2,
    )
    estilo_titulo = ParagraphStyle(
        "RescEUTitulo",
        parent=estilos["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=22,
        textColor=azul_marino,
        spaceAfter=8,
    )
    estilo_subtitulo = ParagraphStyle(
        "RescEUSubtitulo",
        parent=estilos["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11.5,
        leading=15,
        textColor=verde_azulado,
        spaceBefore=14,
        spaceAfter=6,
    )
    estilo_normal = ParagraphStyle(
        "RescEUNormal",
        parent=estilos["Normal"],
        fontName="Helvetica",
        fontSize=9.2,
        leading=13.5,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=4,
    )
    estilo_aviso = ParagraphStyle(
        "RescEUAviso",
        parent=estilos["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#78350F"),
    )
    estilo_celda = ParagraphStyle(
        "RescEUCelda",
        parent=estilos["Normal"],
        fontName="Helvetica",
        fontSize=8.8,
        leading=12,
        textColor=colors.HexColor("#0F172A"),
    )
    estilo_celda_bold = ParagraphStyle(
        "RescEUCeldaBold",
        parent=estilo_celda,
        fontName="Helvetica-Bold",
        textColor=azul_marino,
    )
    estilo_celda_header = ParagraphStyle(
        "RescEUCeldaHeader",
        parent=estilo_celda,
        fontName="Helvetica-Bold",
        textColor=colors.white,
    )
    estilo_celda_header_right = ParagraphStyle(
        "RescEUCeldaHeaderRight",
        parent=estilo_celda_header,
        alignment=TA_RIGHT,
    )
    estilo_celda_right = ParagraphStyle(
        "RescEUCeldaRight",
        parent=estilo_celda,
        alignment=TA_RIGHT,
    )
    estilo_celda_check = ParagraphStyle(
        "RescEUCeldaCheck",
        parent=estilo_celda,
        fontName="Helvetica-Bold",
        textColor=verde_azulado,
    )

    elementos = []

    elementos.append(
        Paragraph("rescEU-Kit · Prepárate para las próximas 72 horas", estilo_marca)
    )
    elementos.append(
        Paragraph("Ficha de preparación familiar — 72 horas", estilo_titulo)
    )

    aviso_tabla = Table(
        [
            [
                Paragraph(
                    "<b>AVISO INFORMATIVO:</b> Documento generado mediante el prototipo "
                    "formativo rescEU-Kit con fines exclusivamente orientativos. No "
                    "constituye un servicio oficial de Protección Civil ni de la Unión "
                    "Europea, ni acredita una compra real o recomendación médica "
                    "individualizada.",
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
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
            ]
        )
    )
    elementos.append(aviso_tabla)
    elementos.append(Spacer(1, 0.25 * cm))

    # 1. Resumen familiar y cálculo de 72 horas (2 columnas con Paragraph para evitar solapes)
    elementos.append(
        Paragraph("1. Resumen familiar y cálculo de 72 horas", estilo_subtitulo)
    )
    fecha_str = pedido.creado_en.strftime("%d/%m/%Y %H:%M")
    calorias_fmt = f"{pedido.calorias_72h_kcal:,}".replace(",", ".")
    persona_txt = "persona" if pedido.total_personas == 1 else "personas"
    adultos_txt = "adulto" if pedido.adultos == 1 else "adultos"
    ninos_txt = "niño" if pedido.ninos == 1 else "niños"
    mayores_txt = "persona mayor" if pedido.mayores == 1 else "personas mayores"

    datos_resumen = [
        [
            Paragraph("Referencia de solicitud", estilo_celda_bold),
            Paragraph(
                f"{pedido.codigo_pedido} (operación simulada sin cobro ni envío real)",
                estilo_celda,
            ),
        ],
        [
            Paragraph("Fecha de generación", estilo_celda_bold),
            Paragraph(fecha_str, estilo_celda),
        ],
        [
            Paragraph("Integrantes de la familia", estilo_celda_bold),
            Paragraph(
                f"{pedido.total_personas} {persona_txt} "
                f"({pedido.adultos} {adultos_txt}, {pedido.ninos} {ninos_txt}, "
                f"{pedido.mayores} {mayores_txt})",
                estilo_celda,
            ),
        ],
        [
            Paragraph("Horizonte planificado", estilo_celda_bold),
            Paragraph("72 horas (3 días)", estilo_celda),
        ],
        [
            Paragraph("Agua potable recomendada", estilo_celda_bold),
            Paragraph(
                f"{pedido.agua_72h_litros} litros (3 L/persona/día × 3 días)",
                estilo_celda,
            ),
        ],
        [
            Paragraph("Calorías totales estimadas", estilo_celda_bold),
            Paragraph(
                f"{calorias_fmt} kcal (2.000 kcal/persona/día × 3 días)",
                estilo_celda,
            ),
        ],
    ]
    tabla_resumen = Table(datos_resumen, colWidths=[5.6 * cm, 11.8 * cm])
    tabla_resumen.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), fondo_claro),
                ("GRID", (0, 0), (-1, -1), 0.5, borde_suave),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    elementos.append(tabla_resumen)

    # 2. Kits seleccionados
    elementos.append(
        Paragraph("2. Kits incluidos en la solicitud (referencia)", estilo_subtitulo)
    )
    filas_kits = [
        [
            Paragraph("Kit", estilo_celda_header),
            Paragraph("Categoría", estilo_celda_header),
            Paragraph("Cant.", estilo_celda_header_right),
            Paragraph("Precio unit.", estilo_celda_header_right),
            Paragraph("Subtotal", estilo_celda_header_right),
        ]
    ]
    for linea in pedido.lineas.select_related("kit").all():
        filas_kits.append(
            [
                Paragraph(linea.kit.nombre, estilo_celda),
                Paragraph(linea.kit.get_categoria_display(), estilo_celda),
                Paragraph(str(linea.cantidad), estilo_celda_right),
                Paragraph(f"{linea.precio_unitario:.2f} €", estilo_celda_right),
                Paragraph(f"{linea.subtotal:.2f} €", estilo_celda_right),
            ]
        )
    filas_kits.append(
        [
            Paragraph("", estilo_celda),
            Paragraph("", estilo_celda),
            Paragraph("", estilo_celda),
            Paragraph("TOTAL REF.", estilo_celda_bold),
            Paragraph(f"{pedido.total:.2f} €", estilo_celda_right),
        ]
    )

    tabla_kits = Table(
        filas_kits,
        colWidths=[5.6 * cm, 4.8 * cm, 1.8 * cm, 2.6 * cm, 2.6 * cm],
    )
    tabla_kits.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), azul_marino),
                ("BACKGROUND", (3, -1), (-1, -1), fondo_claro),
                ("GRID", (0, 0), (-1, -2), 0.5, borde_suave),
                ("BOX", (3, -1), (-1, -1), 0.75, azul_marino),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    elementos.append(tabla_kits)

    # 3. Checklist de preparación
    elementos.append(Paragraph("3. Checklist de preparación familiar", estilo_subtitulo))
    marcados = set(pedido.checklist_json or [])
    filas_check = []
    for clave, etiqueta in ELEMENTOS_CHECKLIST_BASE:
        estado_marca = "[X] Preparado" if clave in marcados else "[ ] Pendiente"
        filas_check.append(
            [
                Paragraph(estado_marca, estilo_celda_check),
                Paragraph(etiqueta, estilo_celda),
            ]
        )

    tabla_check = Table(filas_check, colWidths=[3.4 * cm, 14.0 * cm])
    tabla_check.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.4, borde_suave),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    elementos.append(tabla_check)

    # 4. Recomendaciones prudentes
    elementos.append(
        Paragraph("4. Recomendaciones generales y prudentes", estilo_subtitulo)
    )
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
