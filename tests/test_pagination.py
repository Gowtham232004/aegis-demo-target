from src.pagination import paginate


def test_paginate() -> None:
    assert paginate([1, 2, 3, 4, 5], page=1, page_size=2) == [1, 2]
