from __future__ import annotations

from .models import OrderBook, Quote


def clamp_price(value: float) -> float:
    return min(0.99, max(0.01, round(value, 2)))


def generate_quote(
    *,
    fair_value: float,
    order_book: OrderBook,
    inventory: int,
    base_spread: float = 0.04,
    base_size: int = 5,
) -> Quote:
    if not 0.0 < fair_value < 1.0:
        raise ValueError("fair_value must be between 0 and 1.")

    inventory_skew = max(-0.05, min(0.05, inventory / 1000))
    mid = fair_value - inventory_skew
    half_spread = max(base_spread / 2, (order_book.spread or base_spread) / 2)

    bid = clamp_price(mid - half_spread)
    ask = clamp_price(mid + half_spread)
    if bid >= ask:
        ask = clamp_price(bid + 0.01)

    size = max(1, int(base_size * (1.0 - min(abs(inventory), 100) / 150)))
    return Quote(bid=bid, ask=ask, size=size, reason="inventory-adjusted quote from external fair value")

