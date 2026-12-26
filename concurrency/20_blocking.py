"""time.sleep удерживает поток цикла событий. Только после возврата
управления цикл начнёт B. asyncio.sleep сразу даёт B возможность стартовать.
"""
import asyncio
import time
from common import benchmark


async def work(name, blocking, events):
    events.append(name + "+")
    print(name, "начало")
    if blocking:
        time.sleep(3)
    else:
        await asyncio.sleep(3)
    print(name, "конец")
    events.append(name + "-")
    return name


async def worker_a(blocking, events):
    return await work("A", blocking, events)


async def worker_b(blocking, events):
    return await work("B", blocking, events)


async def run(blocking):
    events = []
    result = await asyncio.gather(worker_a(blocking, events), worker_b(blocking, events))
    print("Порядок", events)
    assert result == ["A", "B"]
    assert (events.index("A-") < events.index("B+")) == blocking


if __name__ == "__main__":
    _, a = benchmark("time.sleep", lambda: asyncio.run(run(True)))
    _, b = benchmark("asyncio.sleep", lambda: asyncio.run(run(False)))
    print(f"Разница {a-b:.2f} с")
