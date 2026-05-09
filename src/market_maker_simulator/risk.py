from __future__ import annotations

from .models import Quote, RiskLimits


def check_quote(quote: Quote, *, current_position: int, limits: RiskLimits) -> list[str]:
    issues: list[str] = []

    if quote.size > limits.max_order_size:
        issues.append("order size exceeds max_order_size")

    if abs(current_position) + quote.size > limits.max_position:
        issues.append("quote would exceed max_position")

    if quote.ask - quote.bid < limits.min_spread:
        issues.append("spread is tighter than min_spread")

    if max(quote.bid, quote.ask) * quote.size > limits.max_notional_per_order:
        issues.append("notional exceeds max_notional_per_order")

    return issues

