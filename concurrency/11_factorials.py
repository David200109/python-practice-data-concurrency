"""Пул переиспользует четыре процесса вместо запуска двадцати.
Для коротких вычислений время старта может превысить время самой работы.
"""
from math import factorial
from concurrent.futures import ProcessPoolExecutor
from common import benchmark, compare
from processes import process_map


def calculate_factorial(number):
    return factorial(number)


def pooled(numbers):
    with ProcessPoolExecutor(4) as pool:
        return list(pool.map(calculate_factorial, numbers))


if __name__ == "__main__":
    numbers = list(range(1000, 21000, 1000))
    times = {}
    try:
        seq, times["Последовательно"] = benchmark("Последовательно", lambda: list(map(calculate_factorial, numbers)))
        par, times["Process"] = benchmark("Process", lambda: process_map(calculate_factorial, numbers))
        pool, times["Пул"] = benchmark("Пул", lambda: pooled(numbers))
    except (ValueError, TypeError, RuntimeError, OverflowError) as error:
        print("Ошибка вычисления", error)
        raise
    assert len(seq) == 20 and seq == par == pool
    print("Число и длина факториала в битах", [(n, v.bit_length()) for n, v in zip(numbers, seq)])
    compare(times)
    print(f"Разница Process и пула {times['Process']-times['Пул']:.3f} с")
