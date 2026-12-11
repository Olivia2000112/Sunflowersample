
import csv
import copy
import random
import unittest
from pathlib import Path

import sorting


# CSV File Path
SAMPLE_CSV = (
    Path(__file__).parent
    / "data"
    / "sample_products.csv"
)


# --------------------------------------------------
# Load Products
# --------------------------------------------------

def load_products(path):
    items = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            items.append({
                "id": int(row["id"]),
                "name": row["name"],
                "category": row["category"],
                "price": int(row["price"]),
                "stock": int(row["stock"])
            })

    return items


# --------------------------------------------------
# Generate Products for Testing
# --------------------------------------------------

def generate_products(n, seed=3):
    rng = random.Random(seed)
    items = []

    for i in range(n):
        items.append({
            "id": 2000 + i,
            "name": f"Product {i}",
            "category": "Test",
            "price": rng.randint(100, 10000),
            "stock": rng.randint(0, 100)
        })

    return items


# --------------------------------------------------
# Test Sorting
# --------------------------------------------------

class TestSorting(unittest.TestCase):

    def setUp(self):
        self.products = load_products(SAMPLE_CSV)

    def test_ascending(self):
        result = sorting.sort_by_price(self.products)
        prices = [p["price"] for p in result]

        self.assertEqual(prices, sorted(prices))
        self.assertEqual(result[0]["id"], 1002)

    def test_descending(self):
        result = sorting.sort_by_price(
            self.products,
            descending=True
        )

        prices = [p["price"] for p in result]

        self.assertEqual(prices, sorted(prices, reverse=True))
        self.assertEqual(result[0]["name"], "Office Chair")

    def test_same_price(self):
        for descending in (False, True):
            result = sorting.sort_by_price(
                self.products,
                descending=descending
            )

            for a, b in zip(result, result[1:]):
                if a["price"] == b["price"]:
                    self.assertLess(a["id"], b["id"])

        ids_350 = [
            p["id"]
            for p in sorting.sort_by_price(self.products)
            if p["price"] == 350
        ]

        self.assertEqual(ids_350, [1001, 1007])

    def test_correspondence_kept(self):
        backup = copy.deepcopy(self.products)

        results = [
            sorting.sort_by_price(self.products),
            sorting.sort_by_price(self.products, descending=True),
            sorting.sort_by_price_insertion(self.products),
            sorting.sort_by_price_insertion(
                self.products,
                descending=True
            )
        ]

        for result in results:
            self.assertEqual(
                sorted(result, key=lambda p: p["id"]),
                sorted(backup, key=lambda p: p["id"])
            )

        self.assertEqual(self.products, backup)

    def test_insertion_matches_sorted(self):
        many = generate_products(200, seed=3)

        for descending in (False, True):
            self.assertEqual(
                sorting.sort_by_price_insertion(many, descending),
                sorting.sort_by_price(many, descending)
            )

    def test_empty(self):
        self.assertEqual(sorting.sort_by_price([]), [])
        self.assertEqual(sorting.sort_by_price_insertion([]), [])

    def test_student_sorts(self):
        for func in (
            sorting.sort_by_price_bubble,
            sorting.sort_by_price_selection
        ):
            for descending in (False, True):
                result = func(self.products, descending)

                self.assertEqual(
                    result,
                    sorting.sort_by_price(self.products, descending)
                )


if __name__ == "__main__":
    unittest.main()
