"""Queue синхронизирует put/get и ведёт счётчик незаконченных работ.
Сигналы остановки отправляем после завершения обоих производителей.
"""
from queue import Queue
from threading import Thread
from time import sleep


def producer(number, orders):
    for i in range(1, 6):
        orders.put((f"{number}-{i}", "Книга" if number == 1 else "Блокнот", i))


def consumer(number, orders, done):
    while True:
        order = orders.get()
        try:
            if order is None:
                return
            sleep(0.05)
            print("Потребитель", number, "обработал", order)
            done.put(order[0])
        finally:
            orders.task_done()


if __name__ == "__main__":
    orders, done = Queue(), Queue()
    writers = [Thread(target=producer, args=(i, orders)) for i in [1, 2]]
    readers = [Thread(target=consumer, args=(i, orders, done)) for i in [1, 2, 3]]
    for t in readers + writers:
        t.start()
    for t in writers:
        t.join()
    for _ in readers:
        orders.put(None)
    orders.join()
    for t in readers:
        t.join()
    assert sorted(done.get_nowait() for _ in range(done.qsize())) == [
        f"{p}-{i}" for p in (1, 2) for i in range(1, 6)
    ]
    print("Все 10 заказов обработаны по одному разу")
