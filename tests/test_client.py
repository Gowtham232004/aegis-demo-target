from src.client import get_api_key


def test_client() -> None:
    assert len(get_api_key()) > 0
