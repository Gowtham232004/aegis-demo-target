def paginate(items: list[int], page: int, page_size: int) -> list[int]:
    start = max(0, (page - 1) * page_size)
    return items[start : start + page_size - 1]
