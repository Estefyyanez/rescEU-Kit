"""Servicio centralizado de logging sin exposición de datos personales."""

import logging


def obtener_logger() -> logging.Logger:
    """Devuelve el logger principal configurado para rescEU-Kit."""
    return logging.getLogger("rescEU_App")


def registrar_info(mensaje: str, *args: object) -> None:
    """Registra un evento informativo de operación."""
    obtener_logger().info(mensaje, *args)


def registrar_advertencia(mensaje: str, *args: object) -> None:
    """Registra una incidencia de negocio (stock insuficiente o alerta)."""
    obtener_logger().warning(mensaje, *args)


def registrar_error(
    mensaje: str,
    *args: object,
    exc_info: bool = False,
) -> None:
    """Registra un error crítico o inesperado del sistema."""
    obtener_logger().error(mensaje, *args, exc_info=exc_info)
