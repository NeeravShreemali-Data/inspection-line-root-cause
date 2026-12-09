"""
Integrity checks on the inspection data before any analysis.
Skipped automatically if the (non-redistributable) course dataset is absent.

Run with:  pytest -q
"""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from metrics import DATA, assigned_scope, load_line_a  # noqa: E402

pytestmark = pytest.mark.skipif(not DATA.exists(), reason="course dataset not present")


@pytest.fixture(scope="module")
def df():
    return load_line_a()


def test_29_days_x_3_shifts(df):
    assert len(df) == 87
    assert df.groupby("date").size().eq(3).all()


def test_dates_are_december_2023(df):
    assert df["date"].min().strftime("%Y-%m-%d") == "2023-12-03"
    assert df["date"].max().strftime("%Y-%m-%d") == "2023-12-31"


def test_day_of_week_rebuilt_correctly(df):
    # 3 Dec 2023 was a Sunday (= 1 in the case study's convention)
    assert df.loc[df["date"] == "2023-12-03", "day_of_week"].eq(1).all()


def test_flow_balance_shift_3(df):
    # Every part Shift 3 had to inspect is either inspected or left uninspected
    s3 = df[df["shift"] == 3]
    lhs = s3["workload"]
    rhs = s3["total_inspected"] + s3["not_inspected"]
    assert (lhs == rhs).all()


def test_carry_over_equals_day_shift_leftovers(df):
    # Shift 3's carry-over must equal what Shifts 1 and 2 left uninspected that day
    day = df[df["shift"].isin([1, 2])].groupby("date")["not_inspected"].sum()
    s3 = df[df["shift"] == 3].set_index("date")["carry_over"]
    assert (day == s3).all()


def test_passed_never_exceeds_inspected(df):
    assert (df["passed"] <= df["total_inspected"]).all()


def test_pass_rate_between_0_and_1(df):
    assert df["pass_rate"].dropna().between(0, 1).all()


def test_assigned_scope_is_20_shifts(df):
    scope = assigned_scope(df)
    assert len(scope) == 20
    assert set(scope["day_of_week"]) == {3, 4, 5, 6, 7}
