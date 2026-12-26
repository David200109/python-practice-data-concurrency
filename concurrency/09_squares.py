"""При коротких циклах запуск интерпретаторов и передача данных
могут занять больше времени, чем получается сэкономить на вычислениях.
"""
from common import benchmark
from processes import process_map


def calculate(number):
    return sum(i*i for i in range(1, number+1))


if __name__ == "__main__":
    numbers = [800_000, 900_000, 1_000_000, 1_100_000]
    seq, a = benchmark("По очереди", lambda: list(map(calculate, numbers)))
    par, b = benchmark("Process", lambda: process_map(calculate, numbers))
    print("Суммы", seq, par)
    assert seq == par == [n*(n+1)*(2*n+1)//6 for n in numbers]
    print(f"Ускорение {a/b:.2f}×")
