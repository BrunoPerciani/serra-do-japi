"""Percentage of reclassified ΔNDVI pixels (2013-2023) per analysis unit.

Reproduces Figure 7 of the paper. Each CSV in data/ holds one row per pixel with the
reclassified ΔNDVI class in the column VALUE:

    1 = possible vegetation loss       (ΔNDVI ≤ −0.125)
    2 = no significant change          (−0.125 < ΔNDVI < 0.125)
    3 = possible vegetation gain       (ΔNDVI ≥ 0.125)

Older exports from QGIS coded the classes as 100000, 200000 and 300000; both codings are accepted.

Usage:
    python scripts/reclassified_histogram.py

The Serra do Japi sample is in the repository. The pixel sample of the urban portion of
Jundiaí is not (see data/README.md); while data/sample_urban_jundiai.csv is missing, the
script uses the urban shares reported in the paper for the plot and says so.

Output: results/reclassified/class_shares.csv
        results/reclassified/reclassified_pixels.png
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "results" / "reclassified"

CLASSES = {1: "Possible vegetation loss", 2: "No significant change", 3: "Possible vegetation gain"}
COLORS = {1: "#E74C3C", 2: "#BDBDBD", 3: "#27AE60"}
RECODE = {100000: 1, 200000: 2, 300000: 3}

# Shares reported in the paper (Perciani et al., 2025, Figure 7), used only when a sample is missing.
REPORTED = {
    "Serra do Japi zone (A)": {1: 2.0, 2: 94.5, 3: 3.5},
    "Urban portion of Jundiaí (B)": {1: 8.6, 2: 77.5, 3: 13.9},
}

UNITS = {
    "Serra do Japi zone (A)": DATA / "sample_serra_do_japi.csv",
    "Urban portion of Jundiaí (B)": DATA / "sample_urban_jundiai.csv",
}


def class_shares(path: Path) -> tuple[pd.Series, int]:
    values = pd.read_csv(path)["VALUE"].dropna().astype(int).replace(RECODE)
    shares = values.value_counts(normalize=True).reindex(list(CLASSES), fill_value=0) * 100
    return shares, len(values)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows, shares = [], {}
    for unit, path in UNITS.items():
        if path.exists():
            s, n = class_shares(path)
            source = f"computed from {path.relative_to(ROOT).as_posix()}"
        else:
            s, n = pd.Series(REPORTED[unit]), None
            source = "reported in the paper (sample not in the repository)"
            print(f"Note: {path.name} not found; using the shares reported in the paper for {unit}.")
        shares[unit] = s
        for c, label in CLASSES.items():
            rows.append({"unit": unit, "class": c, "label": label,
                         "percent": round(float(s[c]), 1), "n_pixels": n, "source": source})

    table = pd.DataFrame(rows)
    table["n_pixels"] = table["n_pixels"].astype("Int64")
    table.to_csv(OUT / "class_shares.csv", index=False)
    print(table.drop(columns="source").to_string(index=False))

    # Grouped bar chart (Figure 7).
    units = list(UNITS)
    x = np.arange(len(units))
    width = 0.25
    fig, ax = plt.subplots(figsize=(8, 5))
    for i, c in enumerate(CLASSES):
        vals = [shares[u][c] for u in units]
        ax.bar(x + (i - 1) * width, vals, width=width, color=COLORS[c], edgecolor="black", label=CLASSES[c])
        for xi, v in zip(x, vals):
            ax.text(xi + (i - 1) * width, v + 1, f"{v:.1f}%", ha="center", fontsize=10)
    ax.set_xticks(x, units, fontsize=11)
    ax.set_ylabel("Percentage of total pixels (%)", fontsize=12)
    ax.set_ylim(0, 100)
    ax.set_title("Vegetation change by region – Serra do Japi vs urban Jundiaí (2013–2023)", fontsize=12)
    ax.legend(frameon=False, title="Class")
    fig.tight_layout()
    fig.savefig(OUT / "reclassified_pixels.png", dpi=200)
    print(f"Saved {OUT / 'reclassified_pixels.png'}")


if __name__ == "__main__":
    main()
