"""Учебная модель без выздоровления. На шаге число новых случаев
пропорционально доле ещё не затронутого населения. Коэффициент условный.
"""
from concurrent.futures import ProcessPoolExecutor
from common import benchmark


def simulate(city):
    population, infected = city
    for _ in range(1000):
        infected += 0.004 * infected * (1 - infected / population)
    return round(infected)


def pooled(cities):
    with ProcessPoolExecutor(4) as pool:
        return list(pool.map(simulate, cities, chunksize=8))


if __name__ == "__main__":
    for count in (4, 100, 1000):
        cities = [(10_000 + 30*i, 10 + i % 20) for i in range(count)]
        seq, a = benchmark("По очереди", lambda: list(map(simulate, cities)))
        par, b = benchmark("Пул", lambda: pooled(cities))
        assert seq == par and len(seq) == count
        assert all(initial <= final <= pop for (pop, initial), final in zip(cities, seq))
        print("Городов", count, "результаты", seq, f"ускорение {a/b:.2f}×")
