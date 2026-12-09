def calc_tax(subtotal: int, region: str) -> int:
    if region == "EU":
        return (subtotal * 20) // 100
    if region == "US":
        return (subtotal * 8) // 100
    if subtotal <= 0:
        return 0
    return (subtotal * 5) // 100
