"""Servicio transaccional de pedidos simulados y control de stock (RF-03, RNF-03)."""

from decimal import Decimal
import uuid

from django.db import transaction
from django.utils import timezone

from app.exceptions import (
    AlertaRojaActivaError,
    CantidadInvalidaError,
    ProductoNoDisponibleError,
    StockInsuficienteError,
)
from app.models import Kit, LineaPedido, Pedido
from app.services.logging_service import (
    registrar_advertencia,
    registrar_error,
    registrar_info,
)
from app.services.seguridad_service import cifrar_dato


def _generar_codigo_pedido() -> str:
    """Genera un identificador legible y único para el pedido simulado."""
    fecha = timezone.now().strftime("%Y%m%d")
    sufijo = uuid.uuid4().hex[:6].upper()
    return f"RESCEU-{fecha}-{sufijo}"


@transaction.atomic
def confirmar_pedido_simulado(
    items_solicitados: dict[int, int],
    datos_contacto: dict | None = None,
    resumen_calculo: dict | None = None,
    checklist: list[str] | None = None,
    usuario=None,
) -> Pedido:
    """Confirma un pedido simulado dentro de una transacción ACID.

    Bloquea las filas de inventario implicadas mediante select_for_update para
    impedir ventas concurrentes por encima del stock disponible (excluyendo
    siempre las unidades reservadas para Protección Civil).
    """
    if not items_solicitados:
        raise CantidadInvalidaError(
            "No hay kits seleccionados para confirmar el pedido simulado."
        )

    kit_ids_ordenados = sorted(items_solicitados.keys())
    kits_bloqueados = {
        kit.id: kit
        for kit in Kit.objects.select_for_update()
        .filter(id__in=kit_ids_ordenados)
        .order_by("id")
    }

    lineas_preparadas: list[tuple[Kit, int, Decimal, Decimal]] = []
    total_pedido = Decimal("0.00")

    try:
        for kit_id in kit_ids_ordenados:
            cantidad = items_solicitados[kit_id]
            if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad < 1:
                raise CantidadInvalidaError(
                    "Todas las cantidades del pedido deben ser enteros positivos."
                )

            kit = kits_bloqueados.get(kit_id)
            if kit is None:
                raise ProductoNoDisponibleError(
                    nombre_kit=f"Kit #{kit_id}",
                    motivo="El producto seleccionado ya no existe en el catálogo.",
                )

            if kit.bloqueado_alerta:
                registrar_advertencia(
                    "Checkout bloqueado por alerta roja en sku=%s",
                    kit.sku,
                )
                raise AlertaRojaActivaError(kit.nombre)

            disponible = kit.stock_disponible
            if cantidad > disponible:
                registrar_advertencia(
                    "Checkout rechazado por stock insuficiente: sku=%s "
                    "solicitadas=%s disponibles=%s reservadas=%s",
                    kit.sku,
                    cantidad,
                    disponible,
                    kit.stock_reservado,
                )
                raise StockInsuficienteError(
                    nombre_kit=kit.nombre,
                    solicitadas=cantidad,
                    disponibles=disponible,
                )

            subtotal = kit.precio * cantidad
            total_pedido += subtotal
            lineas_preparadas.append((kit, cantidad, kit.precio, subtotal))

        calculo = resumen_calculo or {}
        adultos = int(calculo.get("adultos", 1))
        ninos = int(calculo.get("ninos", 0))
        mayores = int(calculo.get("mayores", 0))
        total_personas = max(1, adultos + ninos + mayores)
        agua_litros = int(calculo.get("litros_agua_total", total_personas * 9))
        calorias_kcal = int(calculo.get("calorias_totales", total_personas * 6000))

        contacto = datos_contacto or {}
        pedido = Pedido.objects.create(
            codigo_pedido=_generar_codigo_pedido(),
            usuario=usuario if getattr(usuario, "is_authenticated", False) else None,
            total=total_pedido,
            adultos=adultos,
            ninos=ninos,
            mayores=mayores,
            agua_72h_litros=agua_litros,
            calorias_72h_kcal=calorias_kcal,
            checklist_json=checklist or [],
            nombre_contacto_cifrado=cifrar_dato(contacto.get("nombre", "")),
            telefono_cifrado=cifrar_dato(contacto.get("telefono", "")),
            direccion_cifrada=cifrar_dato(contacto.get("direccion", "")),
            codigo_postal=(contacto.get("codigo_postal", "") or "")[:12],
        )

        for kit, cantidad, precio_unit, subtotal in lineas_preparadas:
            LineaPedido.objects.create(
                pedido=pedido,
                kit=kit,
                cantidad=cantidad,
                precio_unitario=precio_unit,
                subtotal=subtotal,
            )
            kit.stock_total -= cantidad
            kit.save(update_fields=["stock_total", "actualizado_en"])

        registrar_info(
            "Pedido simulado confirmado: codigo=%s total=%s lineas=%s",
            pedido.codigo_pedido,
            pedido.total,
            len(lineas_preparadas),
        )
        return pedido

    except (
        CantidadInvalidaError,
        StockInsuficienteError,
        ProductoNoDisponibleError,
    ):
        raise
    except Exception as exc:
        registrar_error(
            "Error inesperado durante la confirmación transaccional del pedido.",
            exc_info=True,
        )
        raise exc
