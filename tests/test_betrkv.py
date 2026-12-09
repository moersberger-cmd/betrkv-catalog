import unittest
from betrkv import ALLOCABLE_CATEGORIES, classify_cost_item, is_non_allocable, non_allocable_sum


class TestBetrKV(unittest.TestCase):
    def test_catalog_has_17_categories(self):
        self.assertEqual(len(ALLOCABLE_CATEGORIES), 17)

    def test_non_allocable_detection(self):
        self.assertTrue(is_non_allocable("Hausverwaltung Pauschale"))
        self.assertTrue(is_non_allocable("Instandhaltungsrücklage WEG"))
        self.assertFalse(is_non_allocable("Grundsteuer B"))

    def test_review_and_sum(self):
        self.assertEqual(classify_cost_item("Malerarbeiten Treppenhaus")["status"], "review")
        items = [
            {"name": "Grundsteuer", "amount": 500},
            {"name": "Reparatur Aufzug", "amount": 420.50},
            {"name": "Verwaltungskosten", "amount": 300.00},
        ]
        self.assertEqual(non_allocable_sum(items), 720.50)


if __name__ == "__main__":
    unittest.main()
