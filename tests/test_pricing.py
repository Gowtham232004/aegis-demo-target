from src.pricing import apply_discount


def test_apply_discount() -> None:
    assert apply_discount(100, 15) == 85
