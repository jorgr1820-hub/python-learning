import unittest

from bubble_sort import bubble_sort


class TestBubbleSort(unittest.TestCase):

    def test_example_from_assignment(self):
        self.assertEqual(bubble_sort([5, 2, 8, 1, 4]), [1, 2, 4, 5, 8])

    def test_empty_list(self):
        self.assertEqual(bubble_sort([]), [])

    def test_single_element(self):
        self.assertEqual(bubble_sort([7]), [7])

    def test_already_sorted(self):
        self.assertEqual(bubble_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(bubble_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        self.assertEqual(bubble_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negative_numbers(self):
        self.assertEqual(bubble_sort([0, -3, 5, -1]), [-3, -1, 0, 5])

    def test_sorts_in_place(self):
        numbers = [5, 2, 8, 1, 4]
        result = bubble_sort(numbers)
        self.assertIs(result, numbers)
        self.assertEqual(numbers, [1, 2, 4, 5, 8])


if __name__ == "__main__":
    unittest.main()
