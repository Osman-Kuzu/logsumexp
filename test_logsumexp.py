import math
import unittest
import logsumexp as m

class T(unittest.TestCase):
    def test_two_zeros(self):
        self.assertAlmostEqual(m.logsumexp([0.0, 0.0]), math.log(2))

    def test_large(self):
        self.assertAlmostEqual(m.logsumexp([1000.0, 1000.0]), 1000.0 + math.log(2))

    def test_empty(self):
        with self.assertRaises(ValueError):
            m.logsumexp([])


if __name__ == "__main__":
    unittest.main()
