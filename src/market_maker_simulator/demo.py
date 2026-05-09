from __future__ import annotations

from .models import OrderBook, RiskLimits
from .quoting import generate_quote
from .risk import check_quote


def main() -> int:
    book = OrderBook(best_bid=0.47, best_ask=0.53)
    quote = generate_quote(fair_value=0.51, order_book=book, inventory=12)
    issues = check_quote(quote, current_position=12, limits=RiskLimits())
    print({"quote": quote, "risk_issues": issues})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

