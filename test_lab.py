import unittest
import numpy as np
from lab import v3


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-9, atol=1e-9)


class ChapterV3(unittest.TestCase):
    def test_experiment(self):
        r = v3()
        check(r['writes'], [[3, 6], [-1, -2]])
        check([r['gate'], r['up'], r['interaction'], r['total']], [-4, 3, -4, -5])
        check(r['gate'] + r['up'] + r['interaction'], r['total'])
        check(r['order_average'], [-6, 1])


if __name__ == "__main__":
    unittest.main()
