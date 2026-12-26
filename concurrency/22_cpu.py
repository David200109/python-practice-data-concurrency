"""В обычном CPython с GIL чистые Python-циклы могут выполняться
параллельно в процессах. Потоки подходят для блокирующего ввода-вывода,
asyncio — для кооперативного ожидания. Цикл без await блокирует прочие задачи.
"""
import asyncio
from threading import Thread
from common import benchmark, compare
from processes import process_map


def calculate(number):
    return sum(i*i + i*i*i for i in range(1, number+1))


def threaded(numbers):
    results = [None] * len(numbers)

    def worker(i, n):
        results[i] = calculate(n)

    threads = [Thread(target=worker, args=(i, n)) for i, n in enumerate(numbers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return results


async def asynchronous(numbers):
    async def work(n):
        return calculate(n)
    return await asyncio.gather(*(work(n) for n in numbers))


if __name__ == "__main__":
    numbers = [1_000_000, 1_200_000, 1_400_000, 1_600_000]
    expected = [n*(n+1)*(2*n+1)//6 + (n*(n+1)//2)**2 for n in numbers]
    times = {}
    for mode, run in {
        "Последовательно": lambda: list(map(calculate, numbers)),
        "threading": lambda: threaded(numbers),
        "multiprocessing": lambda: process_map(calculate, numbers),
        "asyncio": lambda: asyncio.run(asynchronous(numbers)),
    }.items():
        result, times[mode] = benchmark(mode, run)
        assert result == expected
        print(result)
    compare(times)
