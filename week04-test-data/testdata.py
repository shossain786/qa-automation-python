"""Load test cases from the data/ folder."""
import csv
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"


def load_csv(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def load_json(name):
    with open(DATA / name) as f:
        return json.load(f)
