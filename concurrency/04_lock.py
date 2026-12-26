"""Внутри with lock счётчик меняет только один поток. При выходе
из блока, в том числе по исключению, блокировка освобождается.
"""
from threading import Thread, Lock
from common import benchmark

counter = 0
lock = Lock()


def increment(safe):
    global counter
    for _ in range(100_000):
        if safe:
            with lock:
                counter += 1
        else:
            counter += 1


def run(safe):
    global counter
    counter = 0
    threads = [Thread(target=increment, args=(safe,)) for _ in range(5)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("Счётчик", counter, "совпадает с 500000", counter == 500_000)
    if safe:
        assert counter == 500_000


if __name__ == "__main__":
    _, a = benchmark("Без защиты", lambda: run(False))
    _, b = benchmark("Lock", lambda: run(True))
    print(f"Отношение времени с Lock к исходному {b/a:.2f}")
