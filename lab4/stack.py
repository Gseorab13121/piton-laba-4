class Stack:
    """Стек. Последний добавленный элемент извлекается первым."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def peek(self):
        """Посмотреть вершину. Для пустого стека возникает IndexError."""
        if not self:
            raise IndexError("Стек пуст")
        return self._items[-1]

    def pop(self):
        """Снять вершину. Для пустого стека возникает IndexError."""
        if not self:
            raise IndexError("Стек пуст")
        return self._items.pop()

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return bool(self._items)
