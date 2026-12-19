import sys
import unittest

from lab4 import (
    KINDS, Stack, gcd_iterative, gcd_recursive, generate,
    bubble_sort, merge_sort, quickselect,
)
from lab4.benchmark import REPEATS, measure


class GcdTests(unittest.TestCase):
    def test_values(self):
        for gcd in (gcd_iterative, gcd_recursive):
            for a, b, answer in [(48, 18, 6), (-8, 12, 4), (7, -3, 1),
                                 (0, 0, 0), (0, -9, 9), (-5, 0, 5)]:
                with self.subTest(gcd=gcd, a=a, b=b):
                    self.assertEqual(gcd(a, b), answer)

    def test_invalid_arguments(self):
        for gcd in (gcd_iterative, gcd_recursive):
            for bad in ("2", 3.5, None, False):
                self.assertRaises(TypeError, gcd, bad, 2)
                self.assertRaises(TypeError, gcd, 2, bad)

    def test_recursion_limit(self):
        # Соседние числа Фибоначчи требуют много шагов алгоритма Евклида.
        a, b = 1, 1
        for _ in range(sys.getrecursionlimit() + 5):
            a, b = a + b, a
        self.assertRaises(RecursionError, gcd_recursive, a, b)
        self.assertEqual(gcd_iterative(a, b), 1)


class SortingTests(unittest.TestCase):
    sorts = (bubble_sort, merge_sort)

    def test_inputs(self):
        for sort in self.sorts:
            for data in ([], [1], [1, 2, 3], [3, 2, 1], [4, 4], [-2, 5, -2, 0]):
                with self.subTest(sort=sort, data=data):
                    original = data.copy()
                    result = sort(data)
                    self.assertEqual(result, sorted(original))
                    self.assertEqual(data, original)
                    self.assertIsNot(result, data)

    def test_stability(self):
        data = [(2, "Б"), (1, "Г"), (2, "А"), (1, "В")]
        for sort in self.sorts:
            result = sort(data, key=lambda pair: pair[0])
            self.assertEqual(result, [(1, "Г"), (1, "В"), (2, "Б"), (2, "А")])

    def test_wrong_container(self):
        for sort in self.sorts:
            self.assertRaises(TypeError, sort, (3, 1))

    def test_incomparable_values_and_keys(self):
        for sort in self.sorts:
            self.assertRaises(TypeError, sort, [1, "2"])
            self.assertRaises(TypeError, sort, [1, "2"], key=lambda x: x)

    def test_invalid_key(self):
        for sort in self.sorts:
            self.assertRaises(TypeError, sort, [], key=42)

    def test_key_exception(self):
        for sort in self.sorts:
            self.assertRaises(ValueError, sort, ["abc"], key=int)


class StackTests(unittest.TestCase):
    def test_order_and_size(self):
        stack = Stack()
        self.assertFalse(stack)
        stack.push(1)
        stack.push(None)
        self.assertTrue(stack)
        self.assertIsNone(stack.peek())
        self.assertEqual(len(stack), 2)
        self.assertIsNone(stack.pop())
        self.assertEqual(stack.pop(), 1)
        self.assertEqual(len(stack), 0)
        self.assertFalse(stack)

    def test_empty_pop(self):
        self.assertRaises(IndexError, Stack().pop)

    def test_empty_peek(self):
        self.assertRaises(IndexError, Stack().peek)


class DatasetTests(unittest.TestCase):
    def test_sizes_and_seed(self):
        for kind in KINDS:
            with self.subTest(kind=kind):
                self.assertEqual(generate(kind, 0), [])
                self.assertEqual(len(generate(kind, 1)), 1)
                data = generate(kind, 100, seed=7)
                self.assertEqual(len(data), 100)
                self.assertEqual(data, generate(kind, 100, seed=7))

                sample = generate(kind, 10, seed=7)
                repeat = generate(kind, 10, seed=7)
                print(f"\n{kind}, seed=7: {sample}")
                print(f"Повторный запуск: {repeat}")
                self.assertEqual(sample, repeat)

    def test_shapes(self):
        self.assertEqual(generate("ascending", 4), [0, 1, 2, 3])
        self.assertEqual(generate("descending", 4), [3, 2, 1, 0])
        almost = generate("almost", 100, seed=1)
        self.assertEqual(sorted(almost), list(range(100)))
        self.assertEqual(sum(i != x for i, x in enumerate(almost)), 2)
        self.assertLessEqual(len(set(generate("duplicates", 100))), 5)
        self.assertNotEqual(generate("random", 20, 1), generate("random", 20, 2))

    def test_invalid_kind(self):
        self.assertRaises(TypeError, generate, None, 2)
        self.assertRaises(ValueError, generate, "unknown", 2)

    def test_invalid_size(self):
        self.assertRaises(ValueError, generate, "random", -1)
        for size in (True, 1.5, "1"):
            self.assertRaises(TypeError, generate, "random", size)

    def test_invalid_seed(self):
        for seed in (False, 1.5, "1"):
            self.assertRaises(TypeError, generate, "random", 2, seed)


class SelectionTests(unittest.TestCase):
    def test_all_positions(self):
        for data in ([7], [3, 1, -2, 3, 0], [5, 5, 5]):
            original = data.copy()
            for k, expected in enumerate(sorted(data), start=1):
                self.assertEqual(quickselect(data, k), expected)
            self.assertEqual(data, original)

    def test_out_of_range(self):
        self.assertRaises(IndexError, quickselect, [], 1)
        for k in (-1, 0, 3):
            self.assertRaises(IndexError, quickselect, [1, 2], k)

    def test_invalid_types(self):
        self.assertRaises(TypeError, quickselect, (1, 2), 1)
        self.assertRaises(TypeError, quickselect, [1, "2"], 1)
        for k in (True, "1", 1.5):
            self.assertRaises(TypeError, quickselect, [1], k)


class BenchmarkTests(unittest.TestCase):
    def test_independent_inputs(self):
        samples = []

        def record(data):
            samples.append(data)
            return sorted(data)

        original = [2, 1]
        measure(record, original)
        self.assertGreaterEqual(REPEATS, 5)
        self.assertEqual(len(samples), REPEATS)
        self.assertEqual(len({id(x) for x in samples}), REPEATS)
        for sample in samples:
            self.assertIsNot(sample, original)
            self.assertEqual(sample, original)

    def test_wrong_result(self):
        self.assertRaises(ValueError, measure, lambda data: data, [2, 1])
