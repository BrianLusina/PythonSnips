import unittest
from parameterized import parameterized
from utils.test_utils import custom_test_name_func
from algorithms.arrays.maxabsvalexpr import max_abs_val_expr, max_abs_val_expr2

MAX_ABSOLUTE_VALUE_EXPRESSION_TEST_CASES = [
    ([1, 2, 3, 4], [-1, 4, 5, 6], 13),
    ([1, -2, -5, 0, 10], [0, -2, -1, -7, -4], 20),
    ([1, 4, -2, 3], [2, -1, 3, -4], 13),
    ([1000000, -1000000], [-1000000, 1000000], 4000001),
    ([7, 7, 7, 7, 7, 7], [0, 0, 0, 0, 0, 0], 5),
    ([0, 1, 2, 3, 4, 5, 6, 7, 8], [8, 7, 6, 5, 4, 3, 2, 1, 0], 24),
    ([1, 1, 1, 1, -1, -1, -1, -1], [1, -1, 1, -1, 1, -1, 1, -1], 11),
]


class MaxAbsoluteValueExpressionTestCase(unittest.TestCase):
    @parameterized.expand(
        MAX_ABSOLUTE_VALUE_EXPRESSION_TEST_CASES, name_func=custom_test_name_func
    )
    def test_max_value_expression(
        self, arr1: list[int], arr2: list[int], expected: int
    ):
        actual = max_abs_val_expr(arr1, arr2)
        self.assertEqual(expected, actual)

    @parameterized.expand(
        MAX_ABSOLUTE_VALUE_EXPRESSION_TEST_CASES, name_func=custom_test_name_func
    )
    def test_max_value_expression_2(
        self, arr1: list[int], arr2: list[int], expected: int
    ):
        actual = max_abs_val_expr2(arr1, arr2)
        self.assertEqual(expected, actual)


if __name__ == "__main__":
    unittest.main()
