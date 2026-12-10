"""Capa de servicios de negocio de rescEU-Kit."""

from app.services.alerta_service import (
    activar_alerta_roja_simulada,
    actualizar_stock_total,
    alternar_bloqueo_kit,
    desactivar_alerta_roja_simulada,
    obtener_estado_alerta,
    reservar_stock_proteccion_civil,
)
from app.services.calculadora_service import (
    DIAS_AUTONOMIA,
    KCAL_POR_PERSONA_DIA,
    LITROS_AGUA_POR_PERSONA_DIA,
    ResultadoCalculo72h,
    calcular_necesidades_72h,
    guardar_calculo_si_autenticado,
    recomendar_kits_para_calculo,
)
from app.services.carrito_service import (
    actualizar_cantidad_carrito,
    agregar_al_carrito,
    eliminar_del_carrito,
    obtener_items_para_pedido,
    obtener_resumen_carrito,
    vaciar_carrito,
)
from app.services.catalogo_service import (
    listar_kits,
    obtener_kit_por_id,
    obtener_kits_para_comparador,
    obtener_kits_relacionados,
)
from app.services.pedido_service import confirmar_pedido_simulado
from app.services.pdf_service import (
    ELEMENTOS_CHECKLIST_BASE,
    generar_ficha_resiliencia_pdf,
)
from app.services.seguridad_service import cifrar_dato, descifrar_dato

__all__ = [
    "LITROS_AGUA_POR_PERSONA_DIA",
    "KCAL_POR_PERSONA_DIA",
    "DIAS_AUTONOMIA",
    "ResultadoCalculo72h",
    "calcular_necesidades_72h",
    "recomendar_kits_para_calculo",
    "guardar_calculo_si_autenticado",
    "listar_kits",
    "obtener_kit_por_id",
    "obtener_kits_relacionados",
    "obtener_kits_para_comparador",
    "agregar_al_carrito",
    "actualizar_cantidad_carrito",
    "eliminar_del_carrito",
    "vaciar_carrito",
    "obtener_items_para_pedido",
    "obtener_resumen_carrito",
    "confirmar_pedido_simulado",
    "obtener_estado_alerta",
    "reservar_stock_proteccion_civil",
    "actualizar_stock_total",
    "alternar_bloqueo_kit",
    "activar_alerta_roja_simulada",
    "desactivar_alerta_roja_simulada",
    "ELEMENTOS_CHECKLIST_BASE",
    "generar_ficha_resiliencia_pdf",
    "cifrar_dato",
    "descifrar_dato",
]
