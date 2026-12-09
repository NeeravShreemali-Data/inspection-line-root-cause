"""
Load the Little Panda Quality Inspection (LPQI) dataset and calculate the
capacity metrics for Inspection Line A.

The source workbook (INFO8136 Case Study 2, Data Set D) is copyright Conestoga
College and is not included in this repository. Place it at
data/8136_CS2_DataSet_D.xlsx to rerun the analysis.

Metric definitions
------------------
total_inspected  = Received Inspected + Leftover Inspected
carry_over       = parts left uninspected by Shifts 1 and 2 of the same day,
                   which Shift 3 must clear ("Left From Day Shift for 3rd Shift")
workload         = Received + carry_over
pass_rate        = Inspect Pass / total_inspected
utilisation      = total_inspected / Capacity  (capacity is in parts per shift
                   for that shift's product type)
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "8136_CS2_DataSet_D.xlsx"

# Product reference data (from the case study reference tables)
PRODUCTS = pd.DataFrame(
    {
        "product_type": [105, 119, 201],
        "product": ["Alternator", "Tie Rod End", "Ball Joint"],
        "minutes_per_part": [15.4, 2.4, 6.0],      # inspect tests x avg minutes per test
        "parts_per_inspector_shift": [27, 175, 70],
        "sells_for": [184.0, 32.0, 71.0],
        "cost_to_make": [129.0, 17.8, 32.6],
        "other_costs": [36.0, 11.0, 16.5],
    }
).set_index("product_type")

COLS = {
    "Date": "date",
    "Shift": "shift",
    "LineA-ProdType": "product_type",
    "Received": "received",
    "Received Inspected": "received_inspected",
    "Leftover Inspected": "leftover_inspected",
    "Capacity": "capacity",
    "Not Inspected": "not_inspected",
    "Left From Day Shift for 3rd Shift": "carry_over",
    "Inspect Pass": "passed",
    "Inspectors": "inspectors",
}


def load_line_a(path: Path = DATA) -> pd.DataFrame:
    """All shifts for Inspection Line A, with calculated metrics."""
    raw = pd.read_excel(path, sheet_name="Inspect DM", header=6)
    df = raw[list(COLS)].rename(columns=COLS)
    df["date"] = pd.to_datetime(df["date"])
    # Day of Week is an uncalculated formula in the source file: rebuild it (Sunday = 1)
    df["day_of_week"] = (df["date"].dt.weekday + 1) % 7 + 1
    df["day_name"] = df["date"].dt.day_name()
    df["week"] = df["date"].dt.isocalendar().week.astype(int)
    df["product"] = df["product_type"].map(PRODUCTS["product"])

    df["total_inspected"] = df["received_inspected"] + df["leftover_inspected"]
    df["workload"] = df["received"] + df["carry_over"]
    df["pass_rate"] = df["passed"] / df["total_inspected"].where(df["total_inspected"] > 0)
    df["utilisation"] = df["total_inspected"] / df["capacity"].where(df["capacity"] > 0)
    return df


def assigned_scope(df: pd.DataFrame) -> pd.DataFrame:
    """Analyst assignment: Line A, Shift 3, Tuesday to Saturday (day of week 3-7)."""
    return df[(df["shift"] == 3) & df["day_of_week"].between(3, 7)].reset_index(drop=True)
