def apply_discount(price: float, rate: float) -> float:
    if not 0.0 <= rate <= 1.0:
        message = f"rate invalide : {rate!r}"   # une str
        return message   # pas un float
    return price * (1 - rate)


print(apply_discount(100.0, 1.5))
