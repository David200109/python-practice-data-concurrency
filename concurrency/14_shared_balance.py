"""Отдельные безопасные обращения к Value не защищают всю проверку
и запись. Без общего замка более поздняя запись может затереть списание.
"""
from contextlib import nullcontext
from multiprocessing import Value, Process, Queue, Barrier, Lock
from time import sleep


def withdraw_many(balance, lock, start, out):
    start.wait()
    success = 0
    for _ in range(100):
        with lock if lock is not None else nullcontext():
            before = balance.value
            if before >= 100:
                if lock is None:
                    sleep(0.001)
                balance.value = before - 100
                success += 1
    out.put(success)


def run(safe):
    balance = Value("i", 100_000, lock=False)
    lock = Lock() if safe else None
    start, out = Barrier(10), Queue()
    jobs = [Process(target=withdraw_many, args=(balance, lock, start, out)) for _ in range(10)]
    for job in jobs:
        job.start()
    success = sum(out.get(timeout=30) for _ in jobs)
    for job in jobs:
        job.join()
        assert job.exitcode == 0
    out.close()
    expected = 100_000 - 100*success
    print("Защита", safe, "успех", success, "отказ", 1000-success,
          "остаток", balance.value, "ожидалось", expected, "верно", balance.value == expected)
    if safe:
        assert success == 1000 and balance.value == expected == 0


if __name__ == "__main__":
    run(False)
    run(True)
