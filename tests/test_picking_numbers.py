import unittest

from picking_numbers.__main__ import pickingNumbers


class TestSamples(unittest.TestCase):
    """The examples from the problem statement."""

    def test_sample_0(self):
        self.assertEqual(pickingNumbers([4, 6, 5, 3, 3, 1]), 3)

    def test_sample_1(self):
        self.assertEqual(pickingNumbers([1, 2, 2, 3, 1, 2]), 5)

    def test_example(self):
        self.assertEqual(pickingNumbers([1, 1, 2, 2, 4, 4, 5, 5, 5]), 5)


class TestEdgeCases(unittest.TestCase):

    def test_smallest_input(self):
        self.assertEqual(pickingNumbers([1, 2]), 2)

    def test_all_the_same(self):
        self.assertEqual(pickingNumbers([7, 7, 7, 7, 7]), 5)

    def test_difference_of_two_is_too_big(self):
        # 1 and 3 can't go together, so the best is a pair of equal numbers.
        self.assertEqual(pickingNumbers([1, 3, 1, 3]), 2)

    def test_chosen_numbers_do_not_need_to_be_next_to_each_other(self):
        # The 1s and 2s are spread out, but together they still make 4.
        self.assertEqual(pickingNumbers([1, 5, 2, 9, 1, 5, 2]), 4)

    def test_three_neighbouring_values_cannot_all_be_picked(self):
        # 1, 2 and 3 can't all be picked: 1 and 3 differ by 2.
        self.assertEqual(pickingNumbers([1, 2, 3, 2, 1, 3]), 4)

    def test_largest_values(self):
        self.assertEqual(pickingNumbers([98, 99, 1, 99, 98, 50]), 4)

    def test_does_not_change_the_input(self):
        a = [4, 6, 5, 3, 3, 1]
        pickingNumbers(a)
        self.assertEqual(a, [4, 6, 5, 3, 3, 1])


class TestLargeInput(unittest.TestCase):

    def test_hundred_numbers(self):
        # 40 x 10, 35 x 11, 25 x 50 -> best is 10s and 11s together.
        a = [10] * 40 + [11] * 35 + [50] * 25
        self.assertEqual(pickingNumbers(a), 75)

    def test_hundred_numbers_shuffled(self):
        # Same numbers as above, in a mixed-up order.
        a = [10, 50, 11] * 25 + [10] * 15 + [11] * 10
        self.assertEqual(pickingNumbers(a), 75)


if __name__ == '__main__':
    unittest.main()
