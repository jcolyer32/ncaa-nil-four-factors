"""
01_build_data.py  --  ECO 415 course project (NCAAM four factors, pre-NIL vs NIL era)

Reads the raw Barttorvik/Kaggle team-season file and writes the clean
analysis panel that gretl opens:  data/clean/ncaam_panel.csv

Run from the project folder:   python3 scripts/01_build_data.py
"""
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "cbb_2013_2025_barttorvik_kaggle.csv"
OUT = ROOT / "data" / "clean" / "ncaam_panel.csv"

PRE_ERA = [2016, 2017, 2018, 2019]   # after 30-second shot clock (2015-16)
NIL_ERA = [2022, 2023, 2024, 2025]   # NIL rules effective July 1, 2021
# Excluded: 2020 (season cut short), 2021 (COVID season), 2013-2015 (35-second clock)

POWER_CONFS = {"ACC", "B10", "B12", "SEC", "P12", "BE"}

df = pd.read_csv(RAW)

rename = {
    "TEAM": "team", "CONF": "conf", "G": "games", "W": "wins", "YEAR": "year",
    "EFG_O": "efg_o", "EFG_D": "efg_d",
    "TOR": "tov_o", "TORD": "tov_d",
    "ORB": "orb_o", "DRB": "orb_d",
    "FTR": "ftr_o", "FTRD": "ftr_d",
    "3P_O": "fg3_o", "3P_D": "fg3_d", "ADJ_T": "tempo",
    "POSTSEASON": "ncaa_round",
}
df = df.rename(columns=rename)[list(rename.values())]

df = df[df["year"].isin(PRE_ERA + NIL_ERA)].copy()

# Barttorvik counts Division I games only.
# Season-end records include NCAA tournament games in every season except 2024,
# whose source records already stop at Selection Sunday. To measure every season
# the same way, remove NCAA tournament games using the round each team reached.
NCAA_WL = {"Champions": (6, 0), "2ND": (5, 1), "F4": (4, 1), "E8": (3, 1),
           "S16": (2, 1), "R32": (1, 1), "R64": (0, 1), "R68": (0, 1)}
adj = (df["year"] != 2024).astype(int)
ncaa_w = df["ncaa_round"].map(lambda r: NCAA_WL.get(r, (0, 0))[0]) * adj
ncaa_l = df["ncaa_round"].map(lambda r: NCAA_WL.get(r, (0, 0))[1]) * adj
df["wins_all"], df["games_all"] = df["wins"], df["games"]          # season-end, as in source
df["wins"] = df["wins_all"] - ncaa_w                                 # before the NCAA tournament
df["games"] = df["games_all"] - ncaa_w - ncaa_l
df["ncaa_team"] = df["ncaa_round"].notna().astype(int)

# A few scraped rows report more wins than games; those are impossible, so drop them.
bad = df[(df["wins_all"] > df["games_all"]) | (df["wins"] > df["games"])]
if len(bad):
    print("dropping impossible rows (wins > games):")
    print(bad[["team", "year", "games_all", "wins_all"]].to_string(index=False))
df = df.drop(bad.index).copy()

df["winpct"] = 100 * df["wins"] / df["games"]            # OUTCOME: win % before the NCAA tournament
df["winpct_all"] = 100 * df["wins_all"] / df["games_all"]  # season-end win % (original outcome)
df["nil"] = df["year"].isin(NIL_ERA).astype(int)        # 1 = NIL/portal era
df["power"] = df["conf"].isin(POWER_CONFS).astype(int)  # power-conference dummy
# kept for the drop-2024 sensitivity check
df["no_postseason"] = (df["year"] == 2024).astype(int)

# numeric team id for clustering standard errors in gretl
df["team_id"] = df["team"].astype("category").cat.codes + 1

# basic checks
assert df[["winpct", "efg_o", "efg_d", "tov_o", "tov_d",
           "orb_o", "orb_d", "ftr_o", "ftr_d"]].notna().all().all(), "missing values"
assert not df.duplicated(["team", "year"]).any(), "duplicate team-seasons"

df = df.sort_values(["year", "team"])
cols = ["team", "team_id", "conf", "year", "nil", "power", "no_postseason",
        "games", "wins", "winpct", "games_all", "wins_all", "winpct_all",
        "ncaa_team", "ncaa_round",
        "efg_o", "efg_d", "tov_o", "tov_d", "orb_o", "orb_d", "ftr_o", "ftr_d",
        "fg3_o", "fg3_d", "tempo"]
df[cols].to_csv(OUT, index=False)

print(f"wrote {OUT.relative_to(ROOT)}: {len(df)} team-seasons, {df.team.nunique()} teams")
print(df.groupby("year").size().to_string())
