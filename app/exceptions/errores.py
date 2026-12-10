"""Jerarquía de excepciones de dominio para rescEU-Kit."""


class RescEUError(Exception):
    """Excepción base para todos los errores de negocio de rescEU-Kit."""


class CantidadInvalidaError(RescEUError):
    """Se lanza cuando una cantidad introducida es negativa, cero o no válida."""

    def __init__(self, mensaje: str = "La cantidad indicada no es válida.") -> None:
        super().__init__(mensaje)


class StockInsuficienteError(RescEUError):
    """Se lanza cuando se solicitan más unidades que el stock disponible real."""

    def __init__(
        self,
        nombre_kit: str,
        solicitadas: int,
        disponibles: int,
    ) -> None:
        self.nombre_kit = nombre_kit
        self.solicitadas = solicitadas
        self.disponibles = disponibles
        mensaje = (
            f"Stock insuficiente para '{nombre_kit}'. "
            f"Solicitadas: {solicitadas}, disponibles: {disponibles}."
        )
        super().__init__(mensaje)


class ProductoNoDisponibleError(RescEUError):
    """Se lanza cuando un kit no está disponible para venta civil."""

    def __init__(
        self,
        nombre_kit: str,
        motivo: str = "El kit no está disponible en este momento.",
    ) -> None:
        self.nombre_kit = nombre_kit
        self.motivo = motivo
        super().__init__(f"{nombre_kit}: {motivo}")


class AlertaRojaActivaError(ProductoNoDisponibleError):
    """Se lanza cuando un kit está bloqueado por una alerta roja simulada."""

    def __init__(self, nombre_kit: str) -> None:
        super().__init__(
            nombre_kit=nombre_kit,
            motivo=(
                "Reservado temporalmente para envío prioritario de "
                "Protección Civil (simulación de Alerta Roja)."
            ),
        )
