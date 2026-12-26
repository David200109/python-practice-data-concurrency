"""Генерация и деление списка общие для двух вариантов и выполняются
до замеров. Пересылка частей в процессы входит в параллельное время.
"""
import random
from common import benchmark
from processes import process_map


def process_chunk(data):
    return min(data), max(data), sum(data)


def combine(rows):
    return min(r[0] for r in rows), max(r[1] for r in rows), sum(r[2] for r in rows)


if __name__ == "__main__":
    rng = random.Random(42)
    data = rng.choices(range(-100, 101), k=10_000_000)
    size = len(data)//4
    chunks = [data[i:i+size] for i in range(0, len(data), size)]
    assert len(chunks) == 4
    seq, a = benchmark("По очереди", lambda: combine(list(map(process_chunk, chunks))))
    par, b = benchmark("Process", lambda: combine(process_map(process_chunk, chunks)))
    print("Минимум, максимум и сумма", seq, par)
    assert seq == par == process_chunk(data)
    print(f"Ускорение {a/b:.2f}×")
