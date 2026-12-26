"""Журнал хранит фактическое изменение для каждой операции.
При потере записи баланса сумма изменений расходится с остатком.
"""
from contextlib import nullcontext
from threading import Lock, Thread, Barrier
from time import sleep


class BankAccount:
    def __init__(self, balance, safe=True):
        self.balance = balance
        self.lock = Lock() if safe else nullcontext()
        self.log = []

    def change(self, delta):
        with self.lock:
            before = self.balance
            ok = before + delta >= 0
            if ok:
                sleep(0.001)
                self.balance = before + delta
            self.log.append((delta, ok, self.balance))
            return ok

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError(amount)
        return self.change(amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError(amount)
        return self.change(-amount)


def run(safe):
    initial = 4000
    bank = BankAccount(initial, safe)
    ops = [(bank.deposit, 500)]*5 + [(bank.withdraw, 700)]*10 + [(bank.withdraw, 300)]*5
    barrier = Barrier(len(ops))

    def worker(method, amount):
        barrier.wait()
        method(amount)

    threads = [Thread(target=worker, args=op) for op in ops]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    expected = initial
    correct = True
    assert len(bank.log) == len(ops)
    for delta, ok, balance in bank.log:
        print(f"{delta:+} {'успех' if ok else 'отказ'} остаток {balance}")
        correct &= ok == (expected + delta >= 0)
        expected += delta if ok else 0
        correct &= expected == balance and balance >= 0
    print("Защита", safe, "по журналу", expected, "на счёте", bank.balance, "верно", correct)
    if safe:
        assert correct and expected == bank.balance


if __name__ == "__main__":
    run(False)
    run(True)
