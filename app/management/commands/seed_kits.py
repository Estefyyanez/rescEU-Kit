"""Comando idempotente para poblar los cuatro kits de demostración."""

from decimal import Decimal

from django.core.management.base import BaseCommand

from app.models import CategoriaKit, Kit
from app.services import obtener_estado_alerta

KITS_DEMO = [
    {
        "sku": "RESCEU-FAM-72H",
        "nombre": "Kit 72h Familiar Base",
        "categoria": CategoriaKit.FAMILIAR,
        "descripcion": (
            "Conjunto orientativo de demostración pensado para ayudar a un hogar "
            "a organizar agua, raciones no perecederas e iluminación básica durante "
            "72 horas de autonomía."
        ),
        "contenido_orientativo": [
            "Raciones alimentarias orientativas no perecederas (ejemplo 3 días)",
            "Botellas y pastillas potabilizadoras de agua para demostración",
            "Radio portátil AM/FM a pilas o dinamo",
            "Linterna LED, silbato de emergencia y manta térmica",
            "Guía impresa de organización familiar 72h",
        ],
        "imagen_static": "app/img/kit_familiar.svg",
        "precio": Decimal("119.00"),
        "stock_total": 25,
        "stock_reservado": 5,
        "umbral_stock_bajo": 5,
        "personas_recomendadas": 4,
        "peso_kg": Decimal("8.50"),
        "etiqueta": "Recomendado hogar",
    },
    {
        "sku": "RESCEU-MED-TRAUMA",
        "nombre": "Kit Médico/Trauma Primeros Auxilios",
        "categoria": CategoriaKit.TRAUMA,
        "descripcion": (
            "Botiquín educativo estructurado para pequeñas curas, control básico "
            "de heridas y organización de medicación personal en el hogar."
        ),
        "contenido_orientativo": [
            "Vendas elásticas, gasas estériles y apósitos variados",
            "Tijeras de punta roma, pinzas y guantes desechables",
            "Suero fisiológico en monodosis y solución antiséptica",
            "Manta isotérmica de emergencia",
            "Listado orientativo para incluir medicación habitual del hogar",
        ],
        "imagen_static": "app/img/kit_medico.svg",
        "precio": Decimal("64.50"),
        "stock_total": 18,
        "stock_reservado": 4,
        "umbral_stock_bajo": 4,
        "personas_recomendadas": 4,
        "peso_kg": Decimal("2.20"),
        "etiqueta": "Botiquín esencial",
    },
    {
        "sku": "RESCEU-BLK-ENERGIA",
        "nombre": "Kit Blackout Energético",
        "categoria": CategoriaKit.BLACKOUT,
        "descripcion": (
            "Equipamiento orientativo para afrontar cortes prolongados de "
            "suministro eléctrico manteniendo iluminación y comunicación básica."
        ),
        "contenido_orientativo": [
            "Batería externa portátil de alta capacidad (powerbank)",
            "Panel solar plegable de apoyo para carga USB",
            "Farolillo LED recargable + linterna frontal",
            "Pack de pilas AA/AAA de larga duración",
            "Cables multiconector y radio de emergencia con dinamo",
        ],
        "imagen_static": "app/img/kit_blackout.svg",
        "precio": Decimal("94.00"),
        "stock_total": 14,
        "stock_reservado": 3,
        "umbral_stock_bajo": 4,
        "personas_recomendadas": 4,
        "peso_kg": Decimal("3.40"),
        "etiqueta": "Autonomía eléctrica",
    },
    {
        "sku": "RESCEU-GOBAG-45L",
        "nombre": 'Mochila de Evacuación Rápida "Go Bag"',
        "categoria": CategoriaKit.GOBAG,
        "descripcion": (
            "Mochila ligera de preparación rápida para desplazamientos urgentes "
            "con espacio para documentación, agua y abrigo esencial."
        ),
        "contenido_orientativo": [
            "Mochila resistente al agua de 35-45 L con bandas reflectantes",
            "Funda estanca para copias de documentos e identificaciones",
            "Poncho impermeable, manta térmica y silbato",
            "Cantimplora reutilizable y barritas energéticas de ejemplo",
            "Linterna compacta y bolsa de higiene básica",
        ],
        "imagen_static": "app/img/kit_gobag.svg",
        "precio": Decimal("79.00"),
        "stock_total": 20,
        "stock_reservado": 4,
        "umbral_stock_bajo": 5,
        "personas_recomendadas": 2,
        "peso_kg": Decimal("4.10"),
        "etiqueta": "Evacuación rápida",
    },
]


class Command(BaseCommand):
    """Crea o actualiza de forma idempotente los 4 kits de demostración."""

    help = "Carga los cuatro kits iniciales de demostración sin duplicarlos."

    def handle(self, *args, **options) -> None:
        """Ejecuta la carga idempotente del catálogo inicial."""
        creados = 0
        actualizados = 0

        for datos in KITS_DEMO:
            sku = datos["sku"]
            valores = {k: v for k, v in datos.items() if k != "sku"}
            _, creado = Kit.objects.update_or_create(sku=sku, defaults=valores)
            if creado:
                creados += 1
            else:
                actualizados += 1

        obtener_estado_alerta()
        self.stdout.write(
            self.style.SUCCESS(
                f"Catálogo sincronizado: {creados} creados, {actualizados} actualizados."
            )
        )
