"""Каждому аргументу соответствует отдельный Process. Возвращаем
результаты в исходном порядке, даже если процессы завершились иначе.
"""
from multiprocessing import Process, Queue


def worker(index, func, arg, out):
    try:
        out.put((index, func(arg), None))
    except Exception as exc:
        out.put((index, None, repr(exc)))


def process_map(func, args):
    out = Queue()
    jobs = [Process(target=worker, args=(i, func, arg, out)) for i, arg in enumerate(args)]
    for job in jobs:
        job.start()
    # Сначала забираем большие результаты из очереди, затем ждём процессы.
    try:
        rows = [out.get(timeout=90) for _ in jobs]
    finally:
        for job in jobs:
            job.join()
        out.close()
    if any(job.exitcode != 0 for job in jobs):
        raise RuntimeError("Ошибка дочернего процесса")
    rows.sort()
    assert [row[0] for row in rows] == list(range(len(jobs)))
    for i, _, error in rows:
        if error:
            raise RuntimeError(f"Задание {i} завершилось с ошибкой {error}")
    return [value for _, value, _ in rows]
