"""Одна ошибка не отменяет сбор остальных ответов."""
import asyncio
import random
from time import perf_counter


async def fetch_data(source_id):
    print("Запрос", source_id)
    await asyncio.sleep(random.uniform(1, 5))
    if random.random() < 0.3:
        raise ConnectionError(f"Недоступен источник {source_id}")
    return source_id, f"Данные источника {source_id}"


async def main():
    start = perf_counter()
    slots = asyncio.Semaphore(4)

    async def request(i):
        async with slots:
            return await fetch_data(i)

    ids = range(1, 11)
    results = await asyncio.gather(*(request(i) for i in ids), return_exceptions=True)
    failed, success = [], {}
    for i, result in zip(ids, results):
        if isinstance(result, Exception):
            failed.append(i)
            print(result)
        else:
            key, data = result
            assert key == i
            success[key] = data
    assert sorted([*success, *failed]) == list(ids)
    print("Получено", success, "Ошибки", failed)
    print("Время, с", perf_counter() - start)


if __name__ == "__main__":
    asyncio.run(main())
