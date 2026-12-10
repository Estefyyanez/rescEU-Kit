"""Pruebas de excepciones personalizadas, privacidad RGPD y logging (UD7, RNF-04)."""

import logging

from app.exceptions import (
    AlertaRojaActivaError,
    CantidadInvalidaError,
    ProductoNoDisponibleError,
    RescEUError,
    StockInsuficienteError,
)
from app.models import CategoriaKit
from app.services import confirmar_pedido_simulado, descifrar_dato


def test_jerarquia_excepciones_dominio() -> None:
    """Todas las excepciones de negocio heredan de RescEUError."""
    assert issubclass(StockInsuficienteError, RescEUError)
    assert issubclass(CantidadInvalidaError, RescEUError)
    assert issubclass(ProductoNoDisponibleError, RescEUError)
    assert issubclass(AlertaRojaActivaError, ProductoNoDisponibleError)


def test_cifrado_rgpd_en_reposo_sin_datos_en_texto_plano_ni_logs(
    kits_demo,
    caplog,
) -> None:
    """Los datos personales se cifran en base de datos y no se registran en logs."""
    kit = kits_demo[CategoriaKit.FAMILIAR]
    nombre_secreto = "María Pérez Prueba"
    telefono_secreto = "611222333"
    direccion_secreta = "Avenida Resiliencia 42"

    with caplog.at_level(logging.INFO, logger="rescEU_App"):
        pedido = confirmar_pedido_simulado(
            items_solicitados={kit.id: 1},
            datos_contacto={
                "nombre": nombre_secreto,
                "telefono": telefono_secreto,
                "direccion": direccion_secreta,
                "codigo_postal": "28001",
            },
        )

    assert pedido.nombre_contacto_cifrado != nombre_secreto
    assert pedido.telefono_cifrado != telefono_secreto
    assert pedido.direccion_cifrada != direccion_secreta
    assert pedido.nombre_contacto_cifrado.startswith("gAAAAA")

    assert descifrar_dato(pedido.nombre_contacto_cifrado) == nombre_secreto
    assert descifrar_dato(pedido.telefono_cifrado) == telefono_secreto
    assert descifrar_dato(pedido.direccion_cifrada) == direccion_secreta

    texto_logs = caplog.text
    assert nombre_secreto not in texto_logs
    assert telefono_secreto not in texto_logs
    assert direccion_secreta not in texto_logs
