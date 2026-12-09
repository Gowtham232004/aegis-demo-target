from src.billing import subtotal


def test_subtotal() -> None:
    assert subtotal(5, 3) == 15
