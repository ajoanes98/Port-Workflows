"""Pruebas del módulo descuentos."""

from decimal import Decimal

import pytest

from descuentos import aplicar_descuento


@pytest.mark.parametrize(
    ("precio", "porcentaje", "esperado"),
    [
        (200, 0, Decimal("200.00")),
        (200, 100, Decimal("0.00")),
        (200, 15, Decimal("170.00")),
        (Decimal("10.125"), 0, Decimal("10.13")),
    ],
)
def test_aplicar_descuento_casos_validos(precio, porcentaje, esperado):
    assert aplicar_descuento(precio, porcentaje) == esperado


def test_precio_negativo_lanza_value_error():
    with pytest.raises(ValueError, match="negativo"):
        aplicar_descuento(-1, 10)


@pytest.mark.parametrize("porcentaje", [-1, 101])
def test_porcentaje_fuera_de_rango_lanza_value_error(porcentaje):
    with pytest.raises(ValueError, match="entre 0 y 100"):
        aplicar_descuento(100, porcentaje)


@pytest.mark.parametrize(
    ("precio", "porcentaje"),
    [
        (float("nan"), 10),
        (float("inf"), 10),
        (100, float("nan")),
        (100, float("inf")),
    ],
)
def test_nan_o_infinito_lanza_value_error(precio, porcentaje):
    with pytest.raises(ValueError, match="NaN ni infinito"):
        aplicar_descuento(precio, porcentaje)


@pytest.mark.parametrize(
    ("precio", "porcentaje"),
    [
        ("abc", 10),
        (100, None),
        (True, 10),
        (100, False),
        ("100", 10),
    ],
)
def test_tipo_invalido_lanza_type_error(precio, porcentaje):
    with pytest.raises(TypeError, match="numérico"):
        aplicar_descuento(precio, porcentaje)