from market_maker_simulator import OrderBook, RiskLimits, check_quote, generate_quote


def test_quote_generation_keeps_bid_below_ask():
    quote = generate_quote(fair_value=0.52, order_book=OrderBook(0.49, 0.55), inventory=0)
    assert 0.01 <= quote.bid < quote.ask <= 0.99


def test_inventory_skew_reduces_bid_when_long_inventory():
    flat = generate_quote(fair_value=0.52, order_book=OrderBook(0.49, 0.55), inventory=0)
    long = generate_quote(fair_value=0.52, order_book=OrderBook(0.49, 0.55), inventory=50)
    assert long.bid < flat.bid


def test_risk_check_flags_position_limit():
    quote = generate_quote(fair_value=0.52, order_book=OrderBook(0.49, 0.55), inventory=0, base_size=10)
    issues = check_quote(quote, current_position=96, limits=RiskLimits(max_position=100))
    assert "quote would exceed max_position" in issues

