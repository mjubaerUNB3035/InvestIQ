from Data.market_data import get_stock
from Screener.stock_screener import passes_screener


def test_aapl_passes_screener():
    stock = get_stock("AAPL")

    assert passes_screener(stock) is True


def test_unknown_stock():
    try:
        get_stock("UNKNOWN")
        assert False
    except ValueError:
        assert True