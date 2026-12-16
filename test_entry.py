import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate_length(self):
        self.assertTrue(1 <= len(LINE.encode("utf-8")) <= 200)
        self.assertTrue(LINE.strip())

    def test_one_sentence(self):
        self.assertEqual(LINE.count("."), 1)
        self.assertTrue(LINE.endswith("renting."))

    def test_receipt_chain(self):
        # exact duration + external actor + status reversal + punch last
        for anchor in ("two hours", "cleaner", "found a room"):
            self.assertIn(anchor, LINE)

    def test_no_stock_cluster(self):
        low = LINE.lower()
        for stock in ("alarm", "planner", "librarian", "houseplant",
                      "barista", "budget", "receipt", "generous"):
            self.assertNotIn(stock, low)

    def test_economical(self):
        self.assertLessEqual(len(LINE), 85)


if __name__ == "__main__":
    unittest.main()
