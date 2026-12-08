import unittest
from parameterized import parameterized
from utils.test_utils import custom_test_name_func
from algorithms.trees.cycle_length_queries import cycle_length_queries

CYCLE_LENGTH_QUERIES_TEST_CASES = [
    (3, [[5, 3], [4, 7], [2, 3]], [4, 5, 3]),
    (2, [[1, 2]], [2]),
    (4, [[4, 7], [8, 11]], [5, 5]),
    (2, [[2, 3]], [3]),
    (5, [[1, 16], [2, 17]], [5, 4]),
    (10, [[512, 1023], [512, 513]], [19, 3]),
    (25, [[1, 16777216], [16777216, 33554431], [16777216, 16777217]], [25, 49, 3]),
]


class CycleLengthQueriesTestCase(unittest.TestCase):
    @parameterized.expand(
        CYCLE_LENGTH_QUERIES_TEST_CASES, name_func=custom_test_name_func
    )
    def test_cycle_length_queries(
        self, n: int, queries: list[list[int]], expected: list[int]
    ):
        actual = cycle_length_queries(n, queries)
        self.assertEqual(expected, actual)


if __name__ == "__main__":
    unittest.main()
