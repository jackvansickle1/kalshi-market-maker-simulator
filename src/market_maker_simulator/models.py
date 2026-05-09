from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OrderBook:
    best_bid: float | None
    best_ask: float | None

    @property
    def spread(self) -> float | None:
        if self.best_bid is None or self.best_ask is None:
            return None
        return max(0.0, self.best_ask - self.best_bid)


@dataclass(frozen=True)
class Quote:
    bid: float
    ask: float
    size: int
    reason: str


@dataclass(frozen=True)
class RiskLimits:
    max_position: int = 100
    max_order_size: int = 10
    min_spread: float = 0.02
    max_notional_per_order: float = 25.0

