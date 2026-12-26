"""Общие средства измерения и вывода для отдельных задач."""
from statistics import mean
from time import perf_counter

REPEATS = 2


def benchmark(label, run, repeats=REPEATS):
    times = []
    for i in range(repeats):
        start = perf_counter()
        result = run()
        times.append(perf_counter() - start)
        print(f"{label}, запуск {i+1}: {times[-1]:.4f} с")
    print(f"{label}, среднее: {mean(times):.4f} с")
    return result, mean(times)


def timeline(intervals):
    print("Задача     | Начало |  Конец | 1 символ = 0,25 с")
    for name, (start, end) in sorted(intervals.items()):
        offset = " " * round(4 * start)
        bar = "=" * max(1, round(4 * (end - start)))
        print(f"{name!s:10} | {start:6.2f} | {end:6.2f} | {offset}[{bar}]")


def compare(times):
    print("Способ               | Среднее, с")
    for name, elapsed in times.items():
        print(f"{name:20} | {elapsed:.4f}")
    print("Минимум в этом запуске —", min(times, key=times.get))
