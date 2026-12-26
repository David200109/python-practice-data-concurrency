"""Пул повторно использует три потока, оставляя остальные задания
в очереди. Это ограничивает число открытых соединений и расход памяти.
"""
from concurrent.futures import ThreadPoolExecutor
from threading import Thread, Lock
from time import sleep, perf_counter
from common import benchmark, compare

lock = Lock()
active = peak = 0
ids = range(1, 11)


def download(number):
    global active, peak
    name = f"file_{number}.txt"
    with lock:
        active += 1
        peak = max(active, peak)
        print("Начало", name)
    start = perf_counter()
    try:
        sleep(0.1 + 0.05 * (number % 4))
        return name, round(perf_counter() - start, 3)
    finally:
        with lock:
            active -= 1
            print("Загружен", name)


def run(mode):
    global peak
    peak = 0
    if mode == "Последовательно":
        results = list(map(download, ids))
    elif mode == "Thread":
        results = [None] * len(ids)

        def worker(i):
            results[i-1] = download(i)

        threads = [Thread(target=worker, args=(i,)) for i in ids]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    else:
        with ThreadPoolExecutor(3) as pool:
            results = list(pool.map(download, ids))
    print("Файл и время в секундах", results, "Максимум", peak)
    assert [r[0] for r in results] == [f"file_{i}.txt" for i in ids]
    assert active == 0 and 1 <= peak <= {"Последовательно": 1, "Thread": 10, "Пул": 3}[mode]


if __name__ == "__main__":
    times = {}
    for mode in ["Последовательно", "Thread", "Пул"]:
        _, times[mode] = benchmark(mode, lambda: run(mode))
    compare(times)
