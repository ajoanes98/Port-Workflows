"""Pruebas del módulo wishlist_limit."""

from __future__ import annotations

import importlib

import pytest

import wishlist_limit
import wishlist_limit.limit as limit_module
from wishlist_limit import (
    InvalidWishlistLimitError,
    WishlistLimitExceededError,
    can_add_product,
    ensure_can_add_product,
    get_wishlist_limit,
)

DEFAULT_LIMIT = 50


class TestCanAddProduct:
    def test_below_limit_returns_true(self) -> None:
        assert can_add_product(49, DEFAULT_LIMIT) is True

    def test_at_limit_returns_false(self) -> None:
        assert can_add_product(50, DEFAULT_LIMIT) is False

    def test_above_limit_returns_false(self) -> None:
        assert can_add_product(51, DEFAULT_LIMIT) is False


class TestEnsureCanAddProduct:
    def test_allows_when_below_limit(self) -> None:
        ensure_can_add_product(49, DEFAULT_LIMIT)

    def test_raises_at_limit(self) -> None:
        with pytest.raises(WishlistLimitExceededError, match="50"):
            ensure_can_add_product(50, DEFAULT_LIMIT)

    def test_raises_above_limit(self) -> None:
        with pytest.raises(WishlistLimitExceededError, match="50"):
            ensure_can_add_product(51, DEFAULT_LIMIT)

    def test_uses_env_limit_when_limit_omitted(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("WISHLIST_MAX_ITEMS", "10")
        with pytest.raises(WishlistLimitExceededError, match="10"):
            ensure_can_add_product(10)


class TestGetWishlistLimit:
    def test_default_when_env_missing(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("WISHLIST_MAX_ITEMS", raising=False)
        assert get_wishlist_limit() == DEFAULT_LIMIT

    def test_reads_configured_value(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("WISHLIST_MAX_ITEMS", "10")
        assert get_wishlist_limit() == 10

    @pytest.mark.parametrize(
        "raw_value",
        ["0", "-5", "abc", "3.5", "", "  ", "+5", "1_0"],
    )
    def test_invalid_values_raise(
        self, monkeypatch: pytest.MonkeyPatch, raw_value: str
    ) -> None:
        monkeypatch.setenv("WISHLIST_MAX_ITEMS", raw_value)
        with pytest.raises(InvalidWishlistLimitError):
            get_wishlist_limit()


class TestImportSideEffects:
    def test_import_does_not_read_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("WISHLIST_MAX_ITEMS", "not-valid")
        importlib.reload(wishlist_limit)
        importlib.reload(limit_module)