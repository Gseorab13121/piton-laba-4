from random import Random

KINDS = ("random", "ascending", "descending", "almost", "duplicates")


def generate(kind, size, seed=None):
    """Создать список заданного вида. Одинаковый seed повторяет результат."""
    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер не может быть отрицательным")
    if seed is not None and type(seed) is not int:
        raise TypeError("seed должен быть целым числом или None")
    if not isinstance(kind, str):
        raise TypeError("Название набора должно быть строкой")

    rng = Random(seed)
    if kind == "random":
        return [rng.randint(-size, size) for _ in range(size)]
    if kind == "ascending":
        return list(range(size))
    if kind == "descending":
        return list(range(size - 1, -1, -1))
    if kind == "almost":
        data = list(range(size))
        if size >= 2:
            for i in rng.sample(range(size - 1), max(1, size // 100)):
                data[i], data[i + 1] = data[i + 1], data[i]
        return data
    if kind == "duplicates":
        return [rng.randint(-2, 2) for _ in range(size)]
    raise ValueError(f"Неизвестный вид набора: {kind}")
