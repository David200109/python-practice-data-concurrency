# Практикум по Python

[Открыть решённый ноутбук](starter_solved.ipynb) · [Отдельные задания](notebooks/) · [Программы по конкурентности](concurrency/)

## От таблицы к модели

В общем ноутбуке сохранены условия, код, таблицы, графики и выводы. Каждый из 21 отдельных ноутбуков включает собственную подготовку данных. Можно сразу открыть нужный номер и выполнить все ячейки сверху вниз.

| Блок | Задания |
|---|---|
| A · Пингвины | [A1 Аудит](notebooks/A1.ipynb) · [A2 NumPy и Pandas](notebooks/A2.ipynb) · [A3 Масса и тест Уэлча](notebooks/A3.ipynb) · [A4 KNN](notebooks/A4.ipynb) |
| B · Olist | [B1 Восемь таблиц](notebooks/B1.ipynb) · [B2 Очистка дат](notebooks/B2.ipynb) · [B3 Объединение](notebooks/B3.ipynb) · [B4 Сводные таблицы](notebooks/B4.ipynb) · [B5 Четыре графика](notebooks/B5.ipynb) · [B6 Качество данных](notebooks/B6.ipynb) · [B6a Экспорт](notebooks/B6a.ipynb) |
| C · SciPy | [C1 SP и RJ](notebooks/C1.ipynb) · [C2 Линейная алгебра](notebooks/C2.ipynb) · [C3 Интегралы](notebooks/C3.ipynb) · [C4 Порог оценки](notebooks/C4.ipynb) · [C5 Сезонность](notebooks/C5.ipynb) · [C6 ЭКГ](notebooks/C6.ipynb) · [C7 Спецфункции](notebooks/C7.ipynb) |
| D · scikit-learn | [D1 Срок доставки](notebooks/D1.ipynb) · [D2 Опоздания](notebooks/D2.ipynb) · [D3 Выводы](notebooks/D3.ipynb) |

### Результаты

В Olist после отбора осталось 110 189 товарных позиций в 96 470 заказах. Выручку считаем по позициям без стоимости доставки. При анализе сроков, оценок и опозданий каждый заказ учитывается один раз. Опоздание означает доставку после обещанной календарной даты.

* Медиана срока доставки составила 10,2 суток. В модели из C4 средняя оценка пересекает отметку 4 из 5 примерно через 19,24 суток.
* В D1 дерево снизило среднюю абсолютную ошибку с 6,44 до 5,27 суток на тестовой выборке.
* В D2 дерево обнаружило 65,8% опозданий. Из всех его предупреждений подтвердились только 11,8%, поэтому такой подход потребовал бы много лишних проверок.

Выгрузки B6a доступны отдельно. По категориям есть [CSV](exports/category.csv) и [JSON](exports/category.json), по штатам — [Excel](exports/states.xlsx) и [SQLite](exports/states.sqlite).

## Конкурентность и многопоточность

Задачи 1–8 посвящены потокам, 9–14 процессам, 15–20 корутинам. В задачах 21 и 22 сравниваются разные способы выполнения. Все программы используют стандартную библиотеку. Сохраните рядом с ними [common.py](concurrency/common.py) и [processes.py](concurrency/processes.py).

| № | Программа | Пример запуска |
|---|---|---|
| 1 | [Диаграмма двух потоков](concurrency/01_threads.py) | [Вывод](concurrency/examples/01.txt) |
| 2 | [Загрузка десяти файлов](concurrency/02_downloads.py) | [Вывод](concurrency/examples/02.txt) |
| 3 | [Потерянные обновления счётчика](concurrency/03_counter.py) | [Вывод](concurrency/examples/03.txt) |
| 4 | [Защита счётчика через Lock](concurrency/04_lock.py) | [Вывод](concurrency/examples/04.txt) |
| 5 | [Снятие со счёта](concurrency/05_withdraw.py) | [Вывод](concurrency/examples/05.txt) |
| 6 | [Пополнения, снятия и журнал](concurrency/06_journal.py) | [Вывод](concurrency/examples/06.txt) |
| 7 | [Вложенные вызовы с RLock](concurrency/07_rlock.py) | [Вывод](concurrency/examples/07.txt) |
| 8 | [Производители и потребители](concurrency/08_queue.py) | [Вывод](concurrency/examples/08.txt) |
| 9 | [Суммы квадратов в процессах](concurrency/09_squares.py) | [Вывод](concurrency/examples/09.txt) |
| 10 | [Массив из 10 миллионов чисел](concurrency/10_chunks.py) | [Вывод](concurrency/examples/10.txt) |
| 11 | [Факториалы и пул процессов](concurrency/11_factorials.py) | [Вывод](concurrency/examples/11.txt) |
| 12 | [Моделирование по городам](concurrency/12_simulation.py) | [Вывод](concurrency/examples/12.txt) |
| 13 | [Обмен через Pipe и Queue](concurrency/13_exchange.py) | [Вывод](concurrency/examples/13.txt) |
| 14 | [Общий баланс в Value](concurrency/14_shared_balance.py) | [Вывод](concurrency/examples/14.txt) |
| 15 | [Диаграмма двух корутин](concurrency/15_async_timeline.py) | [Вывод](concurrency/examples/15.txt) |
| 16 | [Порядок завершения заказов](concurrency/16_orders.py) | [Вывод](concurrency/examples/16.txt) |
| 17 | [Семафор и четыре лимита](concurrency/17_semaphore.py) | [Вывод](concurrency/examples/17.txt) |
| 18 | [Запросы к источникам и ошибки](concurrency/18_sources.py) | [Вывод](concurrency/examples/18.txt) |
| 19 | [Отмена задач](concurrency/19_cancel.py) | [Вывод](concurrency/examples/19.txt) |
| 20 | [Два способа ожидания](concurrency/20_blocking.py) | [Вывод](concurrency/examples/20.txt) |
| 21 | [Сравнение операций ввода-вывода](concurrency/21_io.py) | [Вывод](concurrency/examples/21.txt) |
| 22 | [Сравнение вычислительных задач](concurrency/22_cpu.py) | [Вывод](concurrency/examples/22.txt) |

Для сравнения времени используется среднее минимум двух запусков с `time.perf_counter()`. В задаче 21 десять ожиданий по две секунды заняли 20,00 с последовательно, 2,00 с в десяти потоках, 4,00 с в пуле из пяти потоков и 2,01 с через asyncio. В задаче 10 пересылка частей массива и запуск процессов заняли больше времени, чем сэкономили параллельные вычисления.

Время и порядок вывода зависят от компьютера и планировщика. В демонстрациях без блокировки допускается расхождение с ожидаемым результатом. Варианты с синхронизацией проверяют итог с помощью `assert`.

## Как запустить

**Google Colab.** Загрузите [starter_solved.ipynb](starter_solved.ipynb) или любой файл из [notebooks](notebooks/). Выполните ячейки по порядку. Если для ЭКГ или экспорта не хватает библиотек, выполните в отдельной ячейке `%pip install pooch openpyxl`.

**Локально.** Проверено на Python 3.12. Из корня репозитория в PowerShell выполните

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab starter_solved.ipynb
```

Для программ по конкурентности достаточно Python. Например, из корня репозитория

```powershell
python concurrency/01_threads.py
python concurrency/14_shared_balance.py
python concurrency/17_semaphore.py
```

При первом запуске ноутбука нужен интернет. CSV сохраняются в `data/` относительно рабочего каталога, выгрузки — в `exports/`. В Colab файлы хранятся до удаления среды выполнения. Для C6 SciPy отдельно загружает пример ЭКГ в свой кэш.

Данные семинара взяты из [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins), [зеркала Olist](https://github.com/stefansphtr/Data-Analytics-Brazilian-Ecommerce/tree/main/data) и [SciPy ECG](https://github.com/scipy/dataset-ecg). Общая стартовая ячейка также скачивает Housing и Superstore из исходного задания.
