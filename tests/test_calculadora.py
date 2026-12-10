"""Pruebas unitarias y de integración de la Calculadora 72h (RF-01)."""

import pytest

from app.exceptions import CantidadInvalidaError
from app.services import calcular_necesidades_72h


def test_calculo_agua_una_persona() -> None:
    """Una persona durante 3 días requiere 9 L de agua y 6.000 kcal."""
    resultado = calcular_necesidades_72h(adultos=1, ninos=0, mayores=0)
    assert resultado.total_personas == 1
    assert resultado.litros_agua_total == 9
    assert resultado.calorias_totales == 6000


def test_calculo_agua_y_calorias_familia() -> None:
    """Una familia de 4 personas (2 adultos, 1 niño, 1 mayor) requiere 36 L y 24.000 kcal."""
    resultado = calcular_necesidades_72h(adultos=2, ninos=1, mayores=1)
    assert resultado.total_personas == 4
    assert resultado.litros_agua_total == 36
    assert resultado.calorias_totales == 24000


@pytest.mark.parametrize(
    "adultos,ninos,mayores",
    [
        (-1, 0, 0),
        (1, -2, 0),
        (1, 0, -1),
        (0, 0, 0),
        ("abc", 0, 0),
    ],
)
def test_rechazo_cantidades_negativas_o_invalidas(adultos, ninos, mayores) -> None:
    """Rechaza cantidades negativas, cero personas o valores no numéricos."""
    with pytest.raises(CantidadInvalidaError):
        calcular_necesidades_72h(adultos=adultos, ninos=ninos, mayores=mayores)


def test_vista_calculadora_calcula_y_guarda_en_sesion(client, kits_demo) -> None:
    """La vista POST /calculadora/ calcula los valores y los guarda en sesión."""
    respuesta = client.post(
        "/calculadora/",
        {"adultos": 2, "ninos": 1, "mayores": 1, "guardar_ficha": "1"},
    )
    assert respuesta.status_code == 200
    datos_sesion = client.session["calculo_72h"]
    assert datos_sesion["total_personas"] == 4
    assert datos_sesion["litros_agua_total"] == 36
    assert datos_sesion["calorias_totales"] == 24000
