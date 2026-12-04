"""Módulo de límite de productos en listas de deseos."""

from wishlist_limit.exceptions import (
    InvalidWishlistLimitError,
    WishlistError,
    WishlistLimitExceededError,
)
from wishlist_limit.limit import can_add_product, ensure_can_add_product, get_wishlist_limit

__all__ = [
    "WishlistError",
    "WishlistLimitExceededError",
    "InvalidWishlistLimitError",
    "get_wishlist_limit",
    "can_add_product",
    "ensure_can_add_product",
]