"""Чтение, прибавление и запись образуют одну критическую секцию.
Если два потока прочтут одно значение, один затрёт результат другого.
Даже серия точных попаданий без задержки не гарантирует безопасность.
"""
from threading import Thread
from time import sleep
from common import benchmark

counter = 0


def increment(delay=False):
    global counter
    for i in range(100_000):
        old = counter
        if delay and i % 1000 == 0:
            sleep(0.001)
        counter = old + 1


def run(delay):
    global counter
    counter = 0
    threads = [Thread(target=increment, args=(delay,)) for _ in range(5)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("Ожидалось 500000, получено", counter, "потеряно", 500_000-counter)
    assert 0 < counter <= 500_000


if __name__ == "__main__":
    for delay in [False, True]:
        benchmark(f"Задержка {delay}", lambda: run(delay), repeats=3)
