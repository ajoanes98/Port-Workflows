"""Pruebas para calcular_costo_envio."""

from decimal import Decimal

import pytest

from shipping.costo_envio import calcular_costo_envio


@pytest.mark.parametrize(
    ("peso", "costo_esperado"),
    [
        (0.5, Decimal("5.00")),
        (1, Decimal("5.00")),
        (1.1, Decimal("7.50")),
        (10, Decimal("27.50")),
        (2, Decimal("7.50")),
        (2.0000001, Decimal("10.00")),
        (1.0000001, Decimal("7.50")),
        (1000, Decimal("2502.50")),
    ],
)
def test_costo_envio_casos_validos(peso: float | int, costo_esperado: Decimal) -> None:
    assert calcular_costo_envio(peso) == costo_esperado


@pytest.mark.parametrize(
    "peso",
    [0, -3, float("nan")],
)
def test_costo_envio_value_error(peso: float | int) -> None:
    with pytest.raises(ValueError, match="positivo mayor que cero"):
        calcular_costo_envio(peso)


def test_costo_envio_infinito_value_error() -> None:
    with pytest.raises(ValueError, match="positivo mayor que cero"):
        calcular_costo_envio(float("inf"))


@pytest.mark.parametrize(
    "peso",
    ["abc", None, True],
)
def test_costo_envio_type_error(peso: object) -> None:
    with pytest.raises(TypeError):
        calcular_costo_envio(peso)  # type: ignore[arg-type]