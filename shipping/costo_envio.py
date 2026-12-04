"""Cálculo del costo de envío en función del peso del paquete (kilogramos)."""

from __future__ import annotations

import math
from decimal import Decimal
from typing import Union

TARIFA_BASE = Decimal("5.00")
INCREMENTO_POR_KG = Decimal("2.50")
PESO_BASE_KG = Decimal("1")

PesoNumerico = Union[int, float, Decimal]


def calcular_costo_envio(peso_kg: PesoNumerico) -> Decimal:
    """
    Calcula el costo de envío según el peso del paquete en kilogramos.

    Regla de tarifas (unidad monetaria genérica):
    - Hasta 1 kg inclusive: tarifa base de 5.00.
    - Por cada kilogramo adicional sobre 1 kg (redondeado hacia arriba): +2.50.

    No se define peso máximo; pesos muy altos se aceptan bajo esta misma regla.

    Args:
        peso_kg: Peso del paquete en kilogramos (int, float o Decimal; no bool).

    Returns:
        Costo cuantizado a dos decimales como ``Decimal``.

    Raises:
        TypeError: Si el tipo no es numérico válido o es booleano.
        ValueError: Si el peso no es positivo, es NaN o es infinito.
    """
    if isinstance(peso_kg, bool):
        raise TypeError("El peso debe ser un número, no un booleano.")

    if not isinstance(peso_kg, (int, float, Decimal)):
        raise TypeError("El peso debe ser un valor numérico (int, float o Decimal).")

    if isinstance(peso_kg, float) and (math.isnan(peso_kg) or math.isinf(peso_kg)):
        raise ValueError("El peso debe ser un número positivo mayor que cero.")

    if isinstance(peso_kg, Decimal):
        peso = peso_kg
    else:
        peso = Decimal(str(peso_kg))

    if peso.is_nan() or peso.is_infinite():
        raise ValueError("El peso debe ser un número positivo mayor que cero.")

    if peso <= 0:
        raise ValueError("El peso debe ser un número positivo mayor que cero.")

    if peso <= PESO_BASE_KG:
        return TARIFA_BASE

    kilos_adicionales = math.ceil(peso - PESO_BASE_KG)
    costo = TARIFA_BASE + Decimal(kilos_adicionales) * INCREMENTO_POR_KG
    return costo.quantize(Decimal("0.01"))