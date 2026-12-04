"""Lógica de límite de productos en la lista de deseos."""

from __future__ import annotations

import os
import re

from wishlist_limit.exceptions import InvalidWishlistLimitError, WishlistLimitExceededError

_ENV_VAR = "WISHLIST_MAX_ITEMS"
_DEFAULT_LIMIT = 50
_POSITIVE_INT_PATTERN = re.compile(r"^[1-9]\d*$")


def _parse_positive_int(raw: str) -> int:
    """Valida y convierte una cadena a entero positivo."""
    value = raw.strip()
    if not value or not _POSITIVE_INT_PATTERN.fullmatch(value):
        raise InvalidWishlistLimitError(
            "WISHLIST_MAX_ITEMS debe ser un entero mayor que 0."
        )
    return int(value)


def get_wishlist_limit() -> int:
    """
    Devuelve el límite de productos por lista de deseos.

    Lee la variable de entorno ``WISHLIST_MAX_ITEMS`` en cada llamada.
    Si no está definida, devuelve 50.
    """
    raw = os.environ.get(_ENV_VAR)
    if raw is None:
        return _DEFAULT_LIMIT
    return _parse_positive_int(raw)


def can_add_product(current_count: int, limit: int) -> bool:
    """
    Indica si se puede agregar un producto más sin superar el límite.

    Args:
        current_count: Cantidad actual de productos en la lista.
        limit: Límite máximo permitido.

    Returns:
        True si ``current_count`` es estrictamente menor que ``limit``.
    """
    return current_count < limit


def ensure_can_add_product(current_count: int, limit: int | None = None) -> None:
    """
    Verifica que se pueda agregar un producto; de lo contrario lanza una excepción.

    Args:
        current_count: Cantidad actual de productos en la lista.
        limit: Límite máximo. Si es None, se obtiene con ``get_wishlist_limit()``.

    Raises:
        WishlistLimitExceededError: Si la lista ya alcanzó el límite.
    """
    effective_limit = limit if limit is not None else get_wishlist_limit()
    if not can_add_product(current_count, effective_limit):
        raise WishlistLimitExceededError(
            f"La lista de deseos alcanzó el límite de {effective_limit} productos"
        )