import sqlite3
import unittest
from run import compare


def row(name, n, s):
    return dict(dimension='month', segment=name, records=str(n), subscriptions=str(s))


class MonthTests(unittest.TestCase):
    def test_different_leaders(self):
        a, b = compare([row('a', 10, 5), row('b', 90, 9)])
        self.assertEqual((a['rate_rank'], a['volume_rank']), (1, 2))
        self.assertAlmostEqual(a['gap_pp'], 36)
        self.assertAlmostEqual(b['subscription_share'], 9/14)

    def test_ties(self):
        rows = compare([row('a', 2, 1), row('b', 4, 2), row('c', 9, 1)])
        self.assertEqual([r['rate_rank'] for r in rows], [1, 1, 3])

    def test_zero_subscriptions(self):
        self.assertIsNone(compare([row('a', 4, 0)])[0]['subscription_share'])

    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError):
            compare([row('A', 2, 1), row(' a ', 4, 3)])

    def test_bad_counts(self):
        for n, s in [(0, 0), (1, 2), (4, -1)]:
            with self.assertRaises(sqlite3.IntegrityError):
                compare([row('x', n, s)])

    def test_other_dimensions(self):
        with self.assertRaises(ValueError):
            compare([dict(dimension='contact')])
