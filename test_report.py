import unittest
from report import load, revenue, top_region


class TestReport(unittest.TestCase):
    def test_revenue(self):
        self.assertEqual(revenue(load()), 12275.00)

    def test_top_region(self):
        self.assertEqual(top_region(load()), "North")
