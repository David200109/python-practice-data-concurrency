"""Задержки определяют порядок завершения. gather возвращает результаты
в порядке аргументов, даже если последний заказ готов первым.
"""
import asyncio
import random
from common import benchmark

rng = random.Random(42)
delays = {i: rng.uniform(1, 4) for i in range(1, 11)}
started, finished = [], []


async def process_order(order_id):
    print("Начат заказ", order_id)
    started.append(order_id)
    await asyncio.sleep(delays[order_id])
    finished.append(order_id)
    print("Готов заказ", order_id)
    return order_id, "готов"


async def run(concurrent):
    started.clear()
    finished.clear()
    if concurrent:
        results = await asyncio.gather(*(process_order(i) for i in delays))
    else:
        results = [await process_order(i) for i in delays]
    print("Старт", started, "Финиш", finished, "Результаты", results)
    assert sorted(started) == sorted(finished) == list(delays)
    assert results == [(i, "готов") for i in delays]
    return results


if __name__ == "__main__":
    seq, a = benchmark("По очереди", lambda: asyncio.run(run(False)))
    par, b = benchmark("gather", lambda: asyncio.run(run(True)))
    assert seq == par
    print(f"Ускорение в {a/b:.2f} раза")
