"""Как и в №1, независимые ожидания перекрываются. Пока одна корутина
ждёт, цикл событий запускает другую. Вычисления идут в одном потоке.
"""
import asyncio
from time import perf_counter
from common import REPEATS, timeline
from statistics import mean


async def wait(name, seconds):
    start = perf_counter() - origin
    print(name, "начало", round(start, 3))
    await asyncio.sleep(seconds)
    end = perf_counter() - origin
    print(name, "конец", round(end, 3))
    intervals[name] = start, end


async def task_a():
    await wait("task_a", 3)


async def task_b():
    await wait("task_b", 5)


async def main():
    global origin, intervals
    for concurrent in [False, True]:
        times = []
        print("gather" if concurrent else "По очереди")
        for _ in range(REPEATS):
            intervals = {}
            origin = perf_counter()
            if concurrent:
                await asyncio.gather(task_a(), task_b())
            else:
                await task_a()
                await task_b()
            times.append(perf_counter() - origin)
            assert set(intervals) == {"task_a", "task_b"}
            assert (intervals["task_b"][0] < intervals["task_a"][1]) == concurrent
            timeline(intervals)
            print("Всего, с", times[-1])
        print("Среднее, с", mean(times))


if __name__ == "__main__":
    asyncio.run(main())
