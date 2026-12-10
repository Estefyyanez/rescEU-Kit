"""Excepciones personalizadas de dominio para rescEU-Kit."""

from app.exceptions.errores import (
    AlertaRojaActivaError,
    CantidadInvalidaError,
    ProductoNoDisponibleError,
    RescEUError,
    StockInsuficienteError,
)

__all__ = [
    "RescEUError",
    "StockInsuficienteError",
    "CantidadInvalidaError",
    "ProductoNoDisponibleError",
    "AlertaRojaActivaError",
]
