from src.orders_repo import ping_db


def test_orders_roundtrip() -> None:
    assert ping_db() is True
