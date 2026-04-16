"""Regression tests for the bubble sort algorithm defined in main.py."""

import unittest

from main import bubble_short


class BubbleSortRegressionTests(unittest.TestCase):
    """Verify that ``bubble_short`` correctly sorts lists in ascending order."""

    def test_pre_sorted_list_remains_sorted(self):
        mylist = [1, 2, 3, 4, 5]
        bubble_short(mylist)
        self.assertEqual(mylist, [1, 2, 3, 4, 5])

    def test_reverse_sorted_list_is_sorted_ascending(self):
        mylist = [5, 4, 3, 2, 1]
        bubble_short(mylist)
        self.assertEqual(mylist, [1, 2, 3, 4, 5])

    def test_list_with_duplicate_values(self):
        mylist = [4, 2, 5, 2, 3, 4, 1]
        bubble_short(mylist)
        self.assertEqual(mylist, [1, 2, 2, 3, 4, 4, 5])


if __name__ == "__main__":
    unittest.main()
