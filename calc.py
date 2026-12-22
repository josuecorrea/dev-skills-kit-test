def soma(a: int, b: int) -> int:
    return a + b


def multiplica(a: int, b: int) -> int:
    return a * b


def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("divisão por zero")
    return a / b
