"""Excepciones del módulo de límite de lista de deseos."""


class WishlistError(Exception):
    """Excepción base para errores de lista de deseos."""


class WishlistLimitExceededError(WishlistError):
    """Se lanza cuando la lista de deseos alcanzó el límite de productos."""


class InvalidWishlistLimitError(WishlistError):
    """Se lanza cuando la configuración del límite no es válida."""