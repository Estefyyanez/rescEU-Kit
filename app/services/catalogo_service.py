"""Servicio de consulta, filtrado y comparación del catálogo de kits (RF-02)."""

from django.db.models import Q, QuerySet

from app.exceptions import ProductoNoDisponibleError
from app.models import CategoriaKit, Kit


def listar_kits(
    categoria: str = "",
    consulta: str = "",
    solo_disponibles: bool = False,
) -> QuerySet[Kit]:
    """Devuelve los kits del catálogo aplicando filtros opcionales."""
    queryset = Kit.objects.all()

    if categoria and categoria in CategoriaKit.values:
        queryset = queryset.filter(categoria=categoria)

    texto = (consulta or "").strip()
    if texto:
        queryset = queryset.filter(
            Q(nombre__icontains=texto)
            | Q(descripcion__icontains=texto)
            | Q(sku__icontains=texto)
        )

    if solo_disponibles:
        queryset = queryset.filter(bloqueado_alerta=False)
        ids_disponibles = [k.id for k in queryset if k.stock_disponible > 0]
        queryset = queryset.filter(id__in=ids_disponibles)

    return queryset


def obtener_kit_por_id(kit_id: int) -> Kit:
    """Obtiene un kit por su identificador o lanza ProductoNoDisponibleError."""
    try:
        return Kit.objects.get(pk=kit_id)
    except Kit.DoesNotExist as exc:
        raise ProductoNoDisponibleError(
            nombre_kit=f"Kit #{kit_id}",
            motivo="El kit solicitado no existe en el catálogo.",
        ) from exc


def obtener_kits_relacionados(kit: Kit, limite: int = 3) -> QuerySet[Kit]:
    """Devuelve otros kits del catálogo para sugerir en la ficha de producto."""
    return Kit.objects.exclude(pk=kit.pk)[:limite]


def obtener_kits_para_comparador(kit_ids: list[int] | None = None) -> QuerySet[Kit]:
    """Devuelve los kits seleccionados para el comparador (o todos por defecto)."""
    if kit_ids:
        return Kit.objects.filter(id__in=kit_ids)
    return Kit.objects.all()
