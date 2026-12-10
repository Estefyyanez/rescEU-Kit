"""Servicio de cálculo de suministros vitales para 72 horas (RF-01)."""

from dataclasses import dataclass

from app.exceptions import CantidadInvalidaError
from app.models import CalculoResiliencia, CategoriaKit, Kit

LITROS_AGUA_POR_PERSONA_DIA = 3
KCAL_POR_PERSONA_DIA = 2000
DIAS_AUTONOMIA = 3


@dataclass(frozen=True)
class ResultadoCalculo72h:
    """Resultado estructurado del cálculo orientativo para 72 horas."""

    adultos: int
    ninos: int
    mayores: int
    total_personas: int
    litros_agua_total: int
    calorias_totales: int
    litros_por_dia: int
    calorias_por_dia: int
    dias: int = DIAS_AUTONOMIA


def _validar_entero_no_negativo(valor: object, nombre_campo: str) -> int:
    """Valida que un campo sea un entero no negativo."""
    if isinstance(valor, bool):
        raise CantidadInvalidaError(
            f"El campo '{nombre_campo}' debe ser un número entero válido."
        )
    try:
        entero = int(valor)
    except (TypeError, ValueError) as exc:
        raise CantidadInvalidaError(
            f"El campo '{nombre_campo}' debe ser un número entero válido."
        ) from exc

    if entero < 0:
        raise CantidadInvalidaError(
            f"El número de {nombre_campo} no puede ser negativo."
        )
    return entero


def calcular_necesidades_72h(
    adultos: object,
    ninos: object = 0,
    mayores: object = 0,
) -> ResultadoCalculo72h:
    """Calcula las necesidades orientativas de agua y calorías para 72 horas.

    Fórmulas obligatorias del enunciado:
    - Agua total = número total de personas × 3 L/persona/día × 3 días.
    - Calorías totales = número total de personas × 2.000 kcal/persona/día × 3 días.
    No se aplican coeficientes diferenciados por edad.
    """
    n_adultos = _validar_entero_no_negativo(adultos, "adultos")
    n_ninos = _validar_entero_no_negativo(ninos, "niños")
    n_mayores = _validar_entero_no_negativo(mayores, "personas mayores")

    total_personas = n_adultos + n_ninos + n_mayores
    if total_personas < 1:
        raise CantidadInvalidaError(
            "Debe indicarse al menos una persona para realizar el cálculo de 72 horas."
        )

    litros_dia = total_personas * LITROS_AGUA_POR_PERSONA_DIA
    calorias_dia = total_personas * KCAL_POR_PERSONA_DIA

    return ResultadoCalculo72h(
        adultos=n_adultos,
        ninos=n_ninos,
        mayores=n_mayores,
        total_personas=total_personas,
        litros_agua_total=litros_dia * DIAS_AUTONOMIA,
        calorias_totales=calorias_dia * DIAS_AUTONOMIA,
        litros_por_dia=litros_dia,
        calorias_por_dia=calorias_dia,
        dias=DIAS_AUTONOMIA,
    )


def recomendar_kits_para_calculo(resultado: ResultadoCalculo72h) -> list[dict]:
    """Sugiere kits del catálogo acordes al tamaño del grupo familiar."""
    recomendaciones: list[dict] = []
    kits = {kit.categoria: kit for kit in Kit.objects.all()}

    kit_familiar = kits.get(CategoriaKit.FAMILIAR)
    if kit_familiar:
        unidades = max(1, (resultado.total_personas + 3) // 4)
        recomendaciones.append(
            {
                "kit": kit_familiar,
                "unidades_sugeridas": unidades,
                "motivo": (
                    f"Cubre las raciones base orientativas para "
                    f"{resultado.total_personas} persona(s)."
                ),
            }
        )

    kit_blackout = kits.get(CategoriaKit.BLACKOUT)
    if kit_blackout:
        recomendaciones.append(
            {
                "kit": kit_blackout,
                "unidades_sugeridas": 1,
                "motivo": "Respaldo de iluminación, radio y carga durante apagones.",
            }
        )

    if resultado.ninos > 0 or resultado.mayores > 0 or resultado.total_personas >= 2:
        kit_trauma = kits.get(CategoriaKit.TRAUMA)
        if kit_trauma:
            recomendaciones.append(
                {
                    "kit": kit_trauma,
                    "unidades_sugeridas": 1,
                    "motivo": "Botiquín básico de primeros auxilios para el hogar.",
                }
            )

    kit_gobag = kits.get(CategoriaKit.GOBAG)
    if kit_gobag:
        recomendaciones.append(
            {
                "kit": kit_gobag,
                "unidades_sugeridas": 1,
                "motivo": "Facilita una evacuación rápida con documentos y agua.",
            }
        )

    return recomendaciones


def guardar_calculo_si_autenticado(
    usuario,
    resultado: ResultadoCalculo72h,
) -> CalculoResiliencia | None:
    """Guarda el cálculo en base de datos si el usuario ha iniciado sesión."""
    if not usuario or not getattr(usuario, "is_authenticated", False):
        return None
    return CalculoResiliencia.objects.create(
        usuario=usuario,
        adultos=resultado.adultos,
        ninos=resultado.ninos,
        mayores=resultado.mayores,
        total_personas=resultado.total_personas,
        litros_agua_72h=resultado.litros_agua_total,
        calorias_kcal_72h=resultado.calorias_totales,
    )
