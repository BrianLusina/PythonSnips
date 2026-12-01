import unittest
from parameterized import parameterized
from utils.test_utils import custom_test_name_func
from algorithms.two_pointers.longest_common_prefix import (
    longest_common_prefix,
    longest_common_prefix_2,
)

LONGEST_COMMON_PREFIX_AFTER_AT_MOST_ONE_REMOVAL_TEST_CASES = [
    ("abxcd", "abcde", 4),
    ("x", "x", 1),
    ("yabc", "abc", 3),
    ("pqrstu", "pqrxuv", 3),
    (
        "abababababababababababababababababababababababababababababababababababababababababababababababababab",
        "abababababababababababababababababababababababababababababababababababababababababababababababababab",
        100,
    ),
    ("aabx", "abx", 3),
    ("zzabc", "zabcx", 4),
    ("banana", "banaba", 4),
    ("xabc", "abc", 3),
    ("pqrs", "pqr", 3),
]


class LongestCommonPrefixAfterAtMostOneRemovalTestCase(unittest.TestCase):
    @parameterized.expand(
        LONGEST_COMMON_PREFIX_AFTER_AT_MOST_ONE_REMOVAL_TEST_CASES,
        name_func=custom_test_name_func,
    )
    def test_longest_common_prefix(self, s: str, t: str, expected: int):
        actual = longest_common_prefix(s, t)
        self.assertEqual(expected, actual)

    @parameterized.expand(
        LONGEST_COMMON_PREFIX_AFTER_AT_MOST_ONE_REMOVAL_TEST_CASES,
        name_func=custom_test_name_func,
    )
    def test_longest_common_prefix_2(self, s: str, t: str, expected: int):
        actual = longest_common_prefix_2(s, t)
        self.assertEqual(expected, actual)


if __name__ == "__main__":
    unittest.main()
