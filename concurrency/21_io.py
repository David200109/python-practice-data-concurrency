"""По очереди удобно выполнять зависимые операции. Потоки подходят для
блокирующих клиентов, пул ограничивает их число. Для множества сетевых
ожиданий с асинхронным API подходит asyncio.
"""
import asyncio
from concurrent.futures import ThreadPoolExecutor
from threading import Thread
from time import perf_counter, sleep
from common import benchmark, timeline, compare

ids = range(1, 11)


def request(i, origin):
    start = perf_counter() - origin
    sleep(2)
    return i, (start, perf_counter() - origin), f"Ответ {i}"


async def async_request(i, origin):
    start = perf_counter() - origin
    await asyncio.sleep(2)
    return i, (start, perf_counter() - origin), f"Ответ {i}"


async def gather(origin):
    return await asyncio.gather(*(async_request(i, origin) for i in ids))


def run(mode):
    origin = perf_counter()
    if mode == "Последовательно":
        results = [request(i, origin) for i in ids]
    elif mode == "threading":
        results = [None] * len(ids)

        def worker(i):
            results[i-1] = request(i, origin)

        threads = [Thread(target=worker, args=(i,)) for i in ids]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
    elif mode == "ThreadPoolExecutor":
        with ThreadPoolExecutor(max_workers=5) as pool:
            results = list(pool.map(lambda i: request(i, origin), ids))
    else:
        results = asyncio.run(gather(origin))
    assert [(i, msg) for i, _, msg in results] == [(i, f"Ответ {i}") for i in ids]
    timeline({i: interval for i, interval, _ in results})
    print([msg for _, _, msg in results])


if __name__ == "__main__":
    times = {}
    for mode in ["Последовательно", "threading", "ThreadPoolExecutor", "asyncio"]:
        _, times[mode] = benchmark(mode, lambda: run(mode))
    compare(times)
