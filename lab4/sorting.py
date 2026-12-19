"""Обе сортировки возвращают новый список и сохраняют порядок равных элементов."""


def _with_keys(items, key):
    """Связываем каждый элемент со значением, по которому его сравниваем."""
    if not isinstance(items, list):
        raise TypeError("Ожидается список")
    if key is None:
        return [(x, x) for x in items]
    if not callable(key):
        raise TypeError("key должен быть функцией или None")
    return [(key(x), x) for x in items]


def bubble_sort(items, key=None):
    """За каждый проход наибольший элемент перемещается вправо."""
    pairs = _with_keys(items, key)
    for end in range(len(pairs) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if pairs[i + 1][0] < pairs[i][0]:
                pairs[i], pairs[i + 1] = pairs[i + 1], pairs[i]
                swapped = True
        if not swapped:
            break
    return [value for _, value in pairs]


def merge_sort(items, key=None):
    """Делим список пополам, сортируем половины и сливаем их."""
    pairs = _with_keys(items, key)
    return [value for _, value in _merge_sort(pairs)]


def _merge_sort(pairs):
    if len(pairs) < 2:
        return pairs
    middle = len(pairs) // 2
    left = _merge_sort(pairs[:middle])
    right = _merge_sort(pairs[middle:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # При равенстве берём элемент слева для сохранения порядка.
        if right[j][0] < left[i][0]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
