"""При независимом ожидании длительности складываются только при
последовательном запуске. В потоках время близко к более долгой операции.
"""
from threading import Thread
from time import perf_counter, sleep
from common import REPEATS, timeline
from statistics import mean


def work(name, seconds):
    start = perf_counter() - origin
    print(name, "начало", round(start, 3))
    sleep(seconds)
    end = perf_counter() - origin
    print(name, "конец", round(end, 3))
    intervals[name] = start, end


def task_a():
    work("task_a", 3)


def task_b():
    work("task_b", 5)


def run(concurrent):
    global origin, intervals
    intervals = {}
    origin = perf_counter()
    if concurrent:
        threads = [Thread(target=task) for task in (task_a, task_b)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    else:
        task_a()
        task_b()
    elapsed = perf_counter() - origin
    assert set(intervals) == {"task_a", "task_b"}
    assert (intervals["task_b"][0] < intervals["task_a"][1]) == concurrent
    timeline(intervals)
    print(f"Всего {elapsed:.3f} с")
    return elapsed


if __name__ == "__main__":
    for concurrent in [False, True]:
        print("Потоки" if concurrent else "По очереди")
        print("Среднее, с", mean(run(concurrent) for _ in range(REPEATS)))
