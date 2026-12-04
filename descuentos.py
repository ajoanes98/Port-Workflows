"""Cálculo de precios con descuento porcentual para el servicio pricing."""

from __future__ import annotations

import math
from decimal import ROUND_HALF_UP, Decimal
from typing import Union

_NUMERICOS = (int, float, Decimal)


def _es_numero_valido(valor: object) -> bool:
    """Indica si el valor es int, float o Decimal (excluye bool)."""
    if isinstance(valor, bool):
        return False
    return isinstance(valor, _NUMERICOS)


def _a_decimal(valor: int | float | Decimal) -> Decimal:
    return Decimal(str(valor))


def _validar_finito(decimal: Decimal, nombre: str) -> None:
    if decimal.is_nan() or decimal.is_infinite():
        raise ValueError(f"El {nombre} no puede ser NaN ni infinito.")


def _validar_tipo(valor: object, nombre: str) -> None:
    if not _es_numero_valido(valor):
        raise TypeError(
            f"El {nombre} debe ser un valor numérico (int, float o Decimal)."
        )


def aplicar_descuento(
    precio: Union[int, float, Decimal],
    porcentaje: Union[int, float, Decimal],
) -> Decimal:
    """
    Aplica un descuento porcentual al precio y devuelve el importe final.

    El resultado se redondea a dos decimales con ``ROUND_HALF_UP`` (redondeo
    comercial) usando ``Decimal`` para evitar errores de coma flotante.

    Args:
        precio: Precio base. Debe ser >= 0.
        porcentaje: Porcentaje de descuento entre 0 y 100, ambos inclusive.

    Returns:
        Precio final como ``Decimal`` con exactamente dos decimales.

    Raises:
        TypeError: Si ``precio`` o ``porcentaje`` no son numéricos válidos.
        ValueError: Si el precio es negativo, el porcentaje está fuera de rango,
            o algún valor es NaN o infinito.
    """
    _validar_tipo(precio, "precio")
    _validar_tipo(porcentaje, "porcentaje")

    if isinstance(precio, float) and (math.isnan(precio) or math.isinf(precio)):
        raise ValueError("El precio no puede ser NaN ni infinito.")
    if isinstance(porcentaje, float) and (
        math.isnan(porcentaje) or math.isinf(porcentaje)
    ):
        raise ValueError("El porcentaje no puede ser NaN ni infinito.")

    precio_dec = _a_decimal(precio)
    porcentaje_dec = _a_decimal(porcentaje)

    _validar_finito(precio_dec, "precio")
    _validar_finito(porcentaje_dec, "porcentaje")

    if precio_dec < 0:
        raise ValueError("El precio no puede ser negativo.")
    if porcentaje_dec < 0 or porcentaje_dec > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100, inclusive.")

    factor = Decimal("1") - porcentaje_dec / Decimal("100")
    resultado = precio_dec * factor
    return resultado.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)