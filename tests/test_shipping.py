from src.shipping import flat_rate


def test_flat_rate() -> None:
    assert flat_rate(1) == 5
    assert flat_rate(3) == 10
