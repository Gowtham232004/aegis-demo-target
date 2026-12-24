import requests


def test_import() -> None:
    assert hasattr(requests, "get")
