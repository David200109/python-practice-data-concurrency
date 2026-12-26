"""cancel запрашивает отмену. В точке ожидания возникает CancelledError.
Освободив ресурсы, передаём исключение дальше, чтобы сохранить статус.
"""
import asyncio


async def worker(number):
    print(number, "выполняется")
    try:
        await asyncio.sleep(10)
        return number
    except asyncio.CancelledError:
        print(number, "обрабатываю отмену")
        raise


async def main():
    tasks = []
    for i in range(1, 6):
        tasks.append(asyncio.create_task(worker(i), name=str(i)))
        print(i, "создана")
    await asyncio.sleep(3)
    for task in tasks[:2]:
        task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)
    for i, task in enumerate(tasks, 1):
        assert task.done() and task.cancelled() == (i <= 2)
        if not task.cancelled():
            assert task.result() == i
        print(i, "отменена" if task.cancelled() else "завершена")


if __name__ == "__main__":
    asyncio.run(main())
