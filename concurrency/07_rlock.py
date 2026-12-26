"""RLock считает вложенные захваты владельцем. Обычный Lock ждёт
освобождения даже тем же потоком. Тайм-аут позволяет завершить опыт.
"""
from threading import Lock, RLock
from contextlib import contextmanager


class BankAccount:
    def __init__(self, balance, lock_type=RLock):
        self.balance = balance
        self.lock = lock_type()

    @contextmanager
    def guard(self):
        if not self.lock.acquire(timeout=0.3):
            raise TimeoutError("Повторный захват заблокирован")
        try:
            yield
        finally:
            self.lock.release()

    def get_balance(self):
        with self.guard():
            return self.balance

    def withdraw(self, amount):
        with self.guard():
            if 0 < amount <= self.balance:
                self.balance -= amount
                return True
            return False

    def withdraw_with_report(self, amount):
        with self.guard():
            before = self.balance
            ok = self.withdraw(amount)
            after = self.get_balance()
            return dict(before=before, requested=amount, success=ok, after=after)


if __name__ == "__main__":
    bank = BankAccount(1000)
    print("RLock", bank.withdraw_with_report(200))
    assert bank.get_balance() == 800
    bank = BankAccount(1000, Lock)
    try:
        bank.withdraw_with_report(200)
    except TimeoutError as error:
        print("Lock", error)
        assert bank.get_balance() == 1000
    else:
        raise AssertionError("Ожидалась блокировка")
