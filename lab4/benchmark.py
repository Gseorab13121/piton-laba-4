"""Запуск из терминала: python -m lab4.benchmark."""

from pathlib import Path
from statistics import median
from time import perf_counter

from .datasets import KINDS, generate
from .sorting import bubble_sort, merge_sort

SIZES = (100, 1000, 10000)
REPEATS = 5
SEED = 42


def measure(sort, data):
    expected = sorted(data)
    times = []
    for _ in range(REPEATS):
        sample = data.copy()
        start = perf_counter()
        result = sort(sample)
        elapsed = perf_counter() - start
        if result != expected:
            raise ValueError("Неверный результат сортировки")
        times.append(elapsed * 1000)
    return median(times)


def main():
    lines = [
        "# Сравнение сортировок",
        "",
        f"Медиана в миллисекундах за {REPEATS} запусков, seed = {SEED}.",
        "",
        "| Набор | Размер | Пузырьковая сортировка, мс | Слияние, мс |",
        "|---|---:|---:|---:|",
    ]
    for kind in KINDS:
        for size in SIZES:
            data = generate(kind, size, SEED)
            bubble = measure(bubble_sort, data)
            merge = measure(merge_sort, data)
            row = f"| {kind} | {size} | {bubble:.4f} | {merge:.4f} |"
            print(row, flush=True)
            lines.append(row)
    Path("benchmark.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
