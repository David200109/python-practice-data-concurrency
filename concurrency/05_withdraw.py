"""Синхронизируем проверку и списание вместе, иначе возможны
несколько успешных снятий на основании одного остатка.
"""
from contextlib import nullcontext
from threading import Lock, Thread, Barrier, current_thread
from time import sleep


class BankAccount:
    def __init__(self, balance, safe=True):
        self.balance = balance
        self.lock = Lock() if safe else nullcontext()

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Нужна положительная сумма")
        with self.lock:
            before = self.balance
            ok = amount <= before
            if ok:
                sleep(0.002)
                self.balance = before - amount
            print(current_thread().name, "снято" if ok else "отказ", amount, "остаток", self.balance)
            return ok


def run(safe):
    account = BankAccount(10_000, safe)
    start = Barrier(20)
    outcomes = [None] * 20

    def worker(i):
        start.wait()
        outcomes[i] = account.withdraw(1000)

    threads = [Thread(target=worker, args=(i,)) for i in range(20)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    success = sum(outcomes)
    correct = account.balance == 10_000 - success*1000 and account.balance >= 0
    print("Защита", safe, "начало 10000, успех", success, "отказ", 20-success,
          "итог", account.balance, "сходится", correct)
    if safe:
        assert correct and success == 10


if __name__ == "__main__":
    run(False)
    run(True)
