"""Average NDVI and annual precipitation in Jundiaí and Serra do Japi, 2013-2023.

Reproduces Figure 5 of the paper and the NDVI variability reported in the text
(sample standard deviation of 0.01 for Serra do Japi and 0.02 for Jundiaí).

Usage:
    python scripts/ndvi_precipitation.py

Input:  data/ndvi_precipitation_2013_2023.csv
Output: results/ndvi_precipitation/ndvi_precipitation_2013_2023.png
        results/ndvi_precipitation/summary.csv
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "ndvi_precipitation_2013_2023.csv"
OUT = ROOT / "results" / "ndvi_precipitation"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA)

    # Summary statistics (sample standard deviation, ddof=1).
    rows = []
    for area, ndvi, prec in [
        ("Jundiaí (municipality)", "ndvi_jundiai", "precip_mm_jundiai"),
        ("Serra do Japi zone", "ndvi_serra_do_japi", "precip_mm_serra_do_japi"),
    ]:
        rows.append(
            {
                "area": area,
                "ndvi_mean": round(df[ndvi].mean(), 4),
                "ndvi_sd": round(df[ndvi].std(ddof=1), 4),
                "ndvi_min_year": int(df.loc[df[ndvi].idxmin(), "year"]),
                "precip_mean_mm": round(df[prec].mean(), 1),
                "precip_min_year": int(df.loc[df[prec].idxmin(), "year"]),
            }
        )
    summary = pd.DataFrame(rows)
    summary.to_csv(OUT / "summary.csv", index=False)
    print(summary.to_string(index=False))

    # Figure 5: NDVI on the left axis, precipitation on the right axis.
    fig, ax1 = plt.subplots(figsize=(10, 6))
    ax1.plot(df["year"], df["ndvi_jundiai"], marker="o", linestyle="-", color="green",
             label="Average NDVI in the municipality of Jundiaí")
    ax1.plot(df["year"], df["ndvi_serra_do_japi"], marker="^", linestyle="--", color="darkgreen",
             label="Average NDVI in the Serra do Japi")
    ax1.set_xlabel("Analysis years")
    ax1.set_ylabel("Average NDVI index")
    ax1.set_xticks(df["year"])

    ax2 = ax1.twinx()
    ax2.plot(df["year"], df["precip_mm_jundiai"], marker="s", linestyle="-.", color="blue",
             label="Annual total precipitation in the municipality of Jundiaí")
    ax2.plot(df["year"], df["precip_mm_serra_do_japi"], marker="d", linestyle=":", color="darkblue",
             label="Annual total precipitation in the Serra do Japi")
    ax2.set_ylabel("Annual total precipitation (mm)")

    ax1.grid(True, linestyle="--", linewidth=0.5, color="gray")
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper center",
               bbox_to_anchor=(0.5, -0.12), ncol=2, frameon=False)
    ax1.set_title("Average NDVI and annual precipitation in Jundiaí and Serra do Japi (2013–2023)")
    fig.tight_layout()
    fig.savefig(OUT / "ndvi_precipitation_2013_2023.png", dpi=200, bbox_inches="tight")
    print(f"Saved {OUT / 'ndvi_precipitation_2013_2023.png'}")


if __name__ == "__main__":
    main()
