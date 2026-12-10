import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from run_analysis import load_tables, run_queries, savings, scorecard  # noqa: E402


@pytest.fixture(scope="module")
def tables():
    return load_tables()


def test_all_queries_run_and_return_rows(tables):
    results = run_queries(tables)
    assert len(results) == 7
    assert all(len(df) > 0 for df in results.values())


def test_savings_match_the_workbook(tables):
    # Values from the workbook's Savings_Plan tab after recalculation.
    s = savings(tables["Loads"], tables["Lanes"])
    assert s["rebid"] == pytest.approx(36752.72, abs=0.01)
    assert s["empty"] == pytest.approx(29970.00, abs=0.01)
    assert s["accessorials"] == pytest.approx(9267.00, abs=0.01)
    assert s["spend"] == pytest.approx(1116925.44, abs=0.01)


def test_sql_and_pandas_agree_on_cost_per_load(tables):
    trend = run_queries(tables)["07_monthly_cost_trend.sql"]
    assert trend["Total_Cost"].sum() == pytest.approx(tables["Loads"]["Total_Cost"].sum(), abs=0.05)


def test_scorecard_rates_are_percentages(tables):
    sc = scorecard(tables["Loads"])
    assert sc[["DIFOT", "CIFOT"]].stack().between(0, 1).all()
