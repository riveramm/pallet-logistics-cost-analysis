"""Draw the README charts from the sample data.

Usage:
    python make_charts.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from run_analysis import load_tables, scorecard, TARGET  # noqa: E402

ROOT = Path(__file__).resolve().parent
BLUE, ORANGE, GREY = "#2f6690", "#e07a2f", "#9aa5b1"


def axes(w=8, h=4.4):
    fig, ax = plt.subplots(figsize=(w, h), dpi=130)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(labelsize=9)
    return fig, ax


def lane_chart(loads, lanes):
    cost = loads.groupby("Lane")["Total_Cost"].mean()
    market = lanes.set_index("Lane")["Market_Rate"]
    gap = (cost - market).sort_values()
    fig, ax = axes()
    ax.barh(gap.index, gap.values, color=ORANGE)
    for y, v in enumerate(gap.values):
        ax.text(v + 1.5, y, f"${v:,.0f}", va="center", fontsize=8)
    ax.set_xlabel("Average cost per load above market rate ($)")
    ax.set_title("Every lane costs more than market", loc="left", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(ROOT / "reports" / "lane_cost_vs_market.png")


def carrier_chart(loads):
    sc = scorecard(loads).sort_values("cost_per_load")
    fig, ax = axes(h=4.8)
    x = range(len(sc))
    ax.bar([i - 0.2 for i in x], 100 * sc["DIFOT"], width=0.4, color=BLUE, label="Deliveries in full, on time (DIFOT)")
    ax.bar([i + 0.2 for i in x], 100 * sc["CIFOT"], width=0.4, color=GREY, label="Collections in full, on time (CIFOT)")
    ax.axhline(100 * TARGET, color=ORANGE, linestyle="--", linewidth=1.2, label=f"{TARGET:.0%} target")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{c}\n${v:,.0f}/load" for c, v in zip(sc.index, sc["cost_per_load"])], fontsize=8)
    ax.set_ylim(60, 102)
    ax.set_ylabel("%")
    ax.set_title("Only the dedicated carrier meets target, at the lowest cost", loc="left",
                 fontsize=12, fontweight="bold")
    ax.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3)
    fig.tight_layout()
    fig.savefig(ROOT / "reports" / "carrier_scorecard.png")


if __name__ == "__main__":
    t = load_tables()
    lane_chart(t["Loads"], t["Lanes"])
    carrier_chart(t["Loads"])
    print("Wrote reports/lane_cost_vs_market.png and reports/carrier_scorecard.png")
