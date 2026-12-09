"""
03_figure_coefplot.py  --  Figure 1 for the ECO 415 paper

Coefficient plot of the eight factor x NIL interactions (change in each Four Factor's
weight in the NIL era), with 95% CIs, for the main model (3) and the no-2024 model (4).
Reads output/tables/table1_main.csv written by 02_analysis.inp.

Run from the project folder:   python3 scripts/03_figure_coefplot.py
"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
rows = {r["variable"]: r for r in csv.DictReader(open(ROOT / "output/tables/table1_main.csv"))}

labels = [
    ("n_efg_o", "Shooting (eFG%)"), ("n_tov_o", "Turnover rate"),
    ("n_orb_o", "Off. rebounding"), ("n_ftr_o", "Free-throw rate"),
    ("n_efg_d", "Opp. shooting (eFG%)"), ("n_tov_d", "Turnovers forced"),
    ("n_orb_d", "Opp. off. rebounding"), ("n_ftr_d", "Opp. free-throw rate"),
]
models = [("m3", "Main model (all 8 seasons)", "#257de0", "o", "#257de0"),
          ("m4_no2024", "Without 2024", "#f47230", "s", "white")]

INK, INK2, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, ax = plt.subplots(figsize=(6.5, 4.3), dpi=200)

n = len(labels)
for j, (key, name, color, marker, face) in enumerate(models):
    off = 0.15 if j == 0 else -0.15            # main model drawn on top
    for i, (var, _) in enumerate(labels):
        b = float(rows[var][f"{key}_coef"]); s = float(rows[var][f"{key}_se"])
        y = n - 1 - i + off
        ax.plot([b - 1.96 * s, b + 1.96 * s], [y, y], color=color, lw=2, solid_capstyle="round")
        ax.plot(b, y, marker=marker, ms=7, mfc=face, mec=color, mew=2, zorder=3)
from matplotlib.lines import Line2D
handles = [Line2D([0], [0], color=c, lw=2, marker=m, ms=7, mfc=f, mec=c, mew=2, label=nm)
           for _, nm, c, m, f in models]

ax.axvline(0, color=INK2, lw=1)
ax.axhline(3.5, color=GRID, lw=1)                     # offense above, defense below
ax.set_yticks(range(n)); ax.set_yticklabels([l for _, l in labels][::-1], color=INK)
ax.text(1.0, 7.45, "Offense", transform=ax.get_yaxis_transform(), ha="right", va="center", color=INK2, fontsize=9)
ax.text(1.0, 3.25, "Defense", transform=ax.get_yaxis_transform(), ha="right", va="center", color=INK2, fontsize=9)
ax.set_xlabel("Change in weight (win % points per factor point), with 95% CI", color=INK)
ax.grid(axis="x", color=GRID, lw=0.8); ax.set_axisbelow(True)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color(INK2)
ax.tick_params(colors=INK2, length=0)
fig.suptitle("Figure 1. Change in each Four Factor's weight in the NIL era", x=0.01, ha="left",
             fontsize=11, color=INK)
ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False,
          fontsize=9, borderaxespad=0.2, handletextpad=0.4)
fig.text(0.01, 0.01, "Interaction coefficients from Table 1, columns (3) and (4). SEs clustered by team.",
         fontsize=8, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
out = ROOT / "output/figures/fig1_era_shift_coefplot.png"
fig.savefig(out, facecolor="white")
print("wrote", out.relative_to(ROOT))
