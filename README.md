# Pallet Logistics Cost Analysis

**Sample data, learning project.** All carriers, lanes, rates and results are fictional.

![Lane cost above market](reports/lane_cost_vs_market.png)

## The question
Where is a pallet service center overpaying for freight, which carriers deliver and collect on time and in full, and how much could be saved in a year?

## The data
600 sample loads from January to June 2026 out of an Orlando service center: deliveries of full pallets and collections of empty pallets on 10 lanes, with six carriers (five over-the-road and one dedicated).

- `data/loads.csv`: one row per load, with linehaul, fuel, accessorials, empty miles, pallets and trailer capacity, and on-time and in-full results
- `data/lanes.csv`: miles and a sample market rate per load for each lane
- `data/carriers.csv`: carrier type and review cycle

## What I built
- **Excel workbook** (`pallet_logistics_cost_analysis.xlsx`), all live formulas:
  - **Lane_Summary:** cost per load against the market rate, empty mile % and trailer fill %
  - **Carrier_Scorecard:** DIFOT (deliveries in full, on time) and CIFOT (collections in full, on time) against a 95% target
  - **Savings_Plan:** a yearly savings estimate with inputs you can change, plus a 3, 6, 9 and 12-month plan
- **Power BI dashboard** built from the same tables: KPI cards, carrier and lane filters, cost per load against market by lane, a monthly trend, and accessorial spend by type
- **SQL:** seven queries in `sql/` (joins, `HAVING`, a subquery, `CASE`), run by `run_analysis.py`, with results in [`reports/query_results.md`](reports/query_results.md)

## What I found
- **Every lane costs more than market.** The gap runs from about $25 per load (Tampa to Orlando) to $114 (Orlando to Atlanta).
- **Only the dedicated carrier met target.** The dedicated carrier hit 100% DIFOT and CIFOT at the lowest cost per load ($775.50). The over-the-road carriers fell short on deliveries, collections or both.
- **Empty miles are 18.5% of all miles,** so pairing collections with deliveries is a real lever.
- **"Truck Order Not Used" is the biggest accessorial,** ahead of layovers, so canceled orders are costing more than delays.
- **Estimated savings: about $76,000 a year, 6.8% of spend.**

| Lever | Yearly estimate |
|---|---:|
| Rebid lanes priced above market (win back half the gap) | $36,753 |
| Cut empty miles by 25% | $29,970 |
| Recover and prevent 30% of accessorial spend | $9,267 |
| **Total** | **$75,990** |

The percentages are assumptions you can change on the Savings_Plan tab or at the top of `run_analysis.py`.

![Carrier scorecard](reports/carrier_scorecard.png)

## How I'd use this at work
- Rebid the most overpriced lanes first, starting with Atlanta.
- Give more volume to carriers that meet DIFOT and CIFOT targets, and review the rest monthly.
- Pair collections with deliveries on the busiest lanes to cut empty miles.
- Track why trucks are ordered and not used, and fix that at the source.

## Power BI measures
```DAX
Cost per Load = DIVIDE(SUM(Loads[Total_Cost]), COUNTROWS(Loads))
DIFOT % = DIVIDE(
    CALCULATE(COUNTROWS(Loads), Loads[Load_Type] = "Delivery", Loads[On_Time] = "Y", Loads[In_Full] = "Y"),
    CALCULATE(COUNTROWS(Loads), Loads[Load_Type] = "Delivery"))
Empty Mile % = DIVIDE(SUM(Loads[Empty_Miles]), SUM(Loads[Miles]) + SUM(Loads[Empty_Miles]))
```

## Run it
```bash
pip install -r requirements.txt
python run_analysis.py
python make_charts.py   # redraws the charts
pytest
```

## Tools
Excel, Power BI, SQL (SQLite), Python (pandas, pytest)

## Copyright
© 2026 Melanie Rivera. All rights reserved. Shared as a portfolio for viewing. Please don't copy, reuse or redistribute this work without permission.
