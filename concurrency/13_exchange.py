"""Pipe даёт два конца двустороннего канала. С очередями выделяем
отдельный путь для ответа, чтобы отправитель не прочитал свой запрос.
"""
import random
from multiprocessing import Pipe, Queue, Process


def stats(data):
    return sum(data), sum(data)/len(data), min(data), max(data)


def sender(tx, rx=None):
    data = random.Random(42).sample(range(1000), 100)
    try:
        if rx is None:
            tx.send(data)
            result = tx.recv()
        else:
            tx.put(data)
            result = rx.get(timeout=10)
        assert result == stats(data)
        print("Pipe" if rx is None else "Queue", "сумма, среднее, min, max", result)
    finally:
        tx.close()
        if rx is not None:
            rx.close()


def receiver(rx, tx=None):
    try:
        if tx is None:
            rx.send(stats(rx.recv()))
        else:
            tx.put(stats(rx.get(timeout=10)))
    finally:
        rx.close()
        if tx is not None:
            tx.close()


def exchange(pipe):
    a, b = Pipe() if pipe else (Queue(), Queue())
    first = Process(target=sender, args=(a,) if pipe else (a, b))
    second = Process(target=receiver, args=(b,) if pipe else (a, b))
    first.start()
    second.start()
    a.close()
    b.close()
    first.join()
    second.join()
    assert first.exitcode == second.exitcode == 0


if __name__ == "__main__":
    exchange(True)
    exchange(False)
