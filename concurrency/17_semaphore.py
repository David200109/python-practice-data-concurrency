"""Семафор задаёт число доступных мест. При малом лимите дольше ждём
в очереди, зато не перегружаем внешний ресурс одновременными запросами.
"""
import asyncio
import random
from common import benchmark, compare

rng = random.Random(42)
delays = {i: rng.uniform(1, 4) for i in range(1, 16)}


async def run(limit):
    slots = asyncio.Semaphore(limit)
    active = peak = 0

    async def process_order(order_id):
        nonlocal active, peak
        async with slots:
            active += 1
            peak = max(active, peak)
            print("Заказ", order_id, "одновременно", active)
            try:
                await asyncio.sleep(delays[order_id])
                return order_id, "готов"
            finally:
                active -= 1

    results = await asyncio.gather(*(process_order(i) for i in delays))
    assert active == 0 and peak == limit
    assert results == [(i, "готов") for i in delays]
    print("Максимум", peak, results)


if __name__ == "__main__":
    times = {}
    for limit in [1, 3, 5, 15]:
        label = f"Лимит {limit}"
        _, times[label] = benchmark(label, lambda: asyncio.run(run(limit)))
    compare(times)
