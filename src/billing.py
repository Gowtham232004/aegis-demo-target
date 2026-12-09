def subtotal(price: int, qty: int) -> int:
    return price * qty


def apply_coupon(amount: int, code: str) -> int:
    if code == 'SAVE10':
        return max(0, amount - 10)
    if code == 'HALF':
        return amount // 2
    return amount
