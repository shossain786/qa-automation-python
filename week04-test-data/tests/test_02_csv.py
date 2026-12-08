"""AFTER: the discount cases come from data/discounts.csv."""
import pytest

from app.pricing import apply_discount
from testdata import load_csv

ROWS = load_csv("discounts.csv")


@pytest.mark.parametrize("row", ROWS, ids=[r["case"] for r in ROWS])
def test_apply_discount(row):
    price = float(row["price"])
    percent = float(row["percent"])
    expected = float(row["expected"])
    assert apply_discount(price, percent) == expected
