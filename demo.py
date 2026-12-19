from lab4 import (
    KINDS, Stack, gcd_iterative, gcd_recursive, generate,
    bubble_sort, merge_sort, quickselect,
)


def main():
    print("НОД(48, 18), цикл:", gcd_iterative(48, 18))
    print("НОД(48, 18), рекурсия:", gcd_recursive(48, 18))

    numbers = [5, -2, 4, 5, 0]
    print("Исходный список:", numbers)
    print("Пузырьковая сортировка:", bubble_sort(numbers))
    print("Слияние:", merge_sort(numbers))
    print("По модулю:", merge_sort(numbers, key=abs))
    print("Третий по возрастанию:", quickselect(numbers, 3))

    stack = Stack()
    stack.push("А")
    stack.push("Б")
    print("Вершина:", stack.peek())
    print("Сняли:", stack.pop())
    print("Размер:", len(stack), "Есть элементы:", bool(stack))

    for kind in KINDS:
        print(kind, generate(kind, 10, seed=42))


if __name__ == "__main__":
    main()
