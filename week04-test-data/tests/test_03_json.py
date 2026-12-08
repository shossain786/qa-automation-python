"""The sign-up cases come from data/signups.json."""
import pytest

from app.accounts import signup_error
from testdata import load_json

CASES = load_json("signups.json")


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["case"])
def test_signup(case):
    assert signup_error(case["user"]) == case["error"]
