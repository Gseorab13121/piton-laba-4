from random import choice


def quickselect(items, k):
    """Найти k-й по возрастанию элемент. Нумерация начинается с 1."""
    if not isinstance(items, list):
        raise TypeError("Ожидается список")
    if type(k) is not int:
        raise TypeError("Номер должен быть целым числом")
    if not 1 <= k <= len(items):
        raise IndexError("Номер элемента вне диапазона")

    while True:
        pivot = choice(items)
        smaller = [x for x in items if x < pivot]
        larger = [x for x in items if pivot < x]
        # Между двумя группами стоят все элементы, равные опорному.
        last_equal = len(items) - len(larger)
        if k <= len(smaller):
            items = smaller
        elif k <= last_equal:
            return pivot
        else:
            k -= last_equal
            items = larger
