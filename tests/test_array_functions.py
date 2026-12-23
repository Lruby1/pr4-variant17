# -*- coding: utf-8 -*-
"""Модульные тесты для функций обработки двумерного массива (вариант 17)."""

import importlib.util
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODULE_PATH = PROJECT_ROOT / "ПР4_вариант17_Мошков.py"

_spec = importlib.util.spec_from_file_location("array_processor", MODULE_PATH)
array_processor = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(array_processor)


class SumRowsAndColumnsTests(unittest.TestCase):
    def test_rectangular_array(self):
        row_sums, column_sums = array_processor.sum_rows_and_columns(
            [[1, 2, 3], [4, 5, 6]]
        )
        self.assertEqual(row_sums, [6, 15])
        self.assertEqual(column_sums, [5, 7, 9])

    def test_negative_numbers(self):
        row_sums, column_sums = array_processor.sum_rows_and_columns(
            [[-1, 2], [3, -4]]
        )
        self.assertEqual(row_sums, [1, -1])
        self.assertEqual(column_sums, [2, -2])


class AverageColumnsTests(unittest.TestCase):
    def test_average_of_each_column(self):
        self.assertEqual(
            array_processor.average_columns([[1, 2], [3, 4]]), [2.0, 3.0]
        )

    def test_single_row(self):
        self.assertEqual(
            array_processor.average_columns([[5, 10, 15]]), [5.0, 10.0, 15.0]
        )

    def test_fractional_result(self):
        self.assertEqual(array_processor.average_columns([[1], [2]]), [1.5])


class SortColumnsTests(unittest.TestCase):
    def test_columns_are_sorted(self):
        source = [[3, 1, 4], [1, 5, 9], [2, 6, 5]]
        expected = [[1, 1, 4], [2, 5, 5], [3, 6, 9]]
        self.assertEqual(array_processor.sort_columns(source), expected)

    def test_original_array_is_not_modified(self):
        source = [[3, 1], [1, 2]]
        result = array_processor.sort_columns(source)
        self.assertEqual(source, [[3, 1], [1, 2]])
        self.assertEqual(result, [[1, 1], [3, 2]])


class MaxAverageRowTests(unittest.TestCase):
    def test_row_with_highest_average(self):
        index, best, averages = array_processor.max_average_row(
            [[1, 2, 3], [5, 5, 5], [0, 0, 0]]
        )
        self.assertEqual(index, 1)
        self.assertAlmostEqual(best, 5.0)
        self.assertEqual(averages, [2.0, 5.0, 0.0])

    def test_first_row_wins_on_tie(self):
        index, best, _ = array_processor.max_average_row([[1, 3], [2, 2]])
        self.assertEqual(index, 0)
        self.assertAlmostEqual(best, 2.0)


class MinOfRowMaxTests(unittest.TestCase):
    def test_minimum_among_row_maxima(self):
        value, row, column, maxima = array_processor.min_of_row_max(
            [[1, 2, 3], [9, 4, 5], [8, 7, 6]]
        )
        self.assertEqual(value, 3)
        self.assertEqual(row, 0)
        self.assertEqual(column, 2)
        self.assertEqual(maxima, [3, 9, 8])

    def test_negative_values(self):
        value, row, column, maxima = array_processor.min_of_row_max(
            [[-5, -1], [-3, -4]]
        )
        self.assertEqual(value, -3)
        self.assertEqual((row, column), (1, 0))
        self.assertEqual(maxima, [-1, -3])

    def test_first_row_wins_on_tie(self):
        value, row, column, maxima = array_processor.min_of_row_max(
            [[5, 1], [1, 5]]
        )
        self.assertEqual(value, 5)
        self.assertEqual((row, column), (0, 0))
        self.assertEqual(maxima, [5, 5])


if __name__ == "__main__":
    unittest.main()
