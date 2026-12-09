# Are Wins Made the Same Way in the NIL Era?

Do the Four Factors (shooting, turnovers, rebounding, free throws) carry the same weight in NCAA Division I men's basketball wins in the NIL/transfer-portal era (2022–2025) as before (2016–2019)?

Course project for ECO 415, Econometrics I (Fall 2026), by Jack Colyer. **Paper:** [paper/Colyer_ECO415_Four_Factors_NIL_F26.pdf](paper/Colyer_ECO415_Four_Factors_NIL_F26.pdf)

## Headline results

| | Pre-NIL weight → NIL weight | Change, 95% CI | % change |
|---|---|---|---|
| Free-throw rate | 0.31 → 0.52 | +0.21 [0.09, 0.32] | +67% |
| Forced turnovers | 2.79 → 2.44 | −0.35 [−0.61, −0.08] | −12% |

- The eight factor × era interactions are jointly significant (robust F(8, 378) = 3.34, p = 0.001).
- The free-throw shift is positive in every robustness check, including dropping any single season.
- The forced-turnover shift and the joint test weaken when 2016 or 2024 is dropped, so that part is suggestive.
- These are associations with an era that also includes the transfer rule, COVID extra eligibility and a deeper 3-point line, not causal effects of NIL.

![Figure 1](output/figures/fig1_era_shift_coefplot.png)

## Data

Barttorvik (T-Rank) team-season statistics, as compiled in Andrew Sundberg's Kaggle [College Basketball Dataset](https://www.kaggle.com/datasets/andrewsundberg/college-basketball-dataset) (`cbb.csv`).

- One row per D1 team per season: 2,851 team-seasons, 379 programs.
- 2020 and 2021 are excluded (season cut short; COVID season).
- Outcome: win % vs. D1 opponents **before the NCAA tournament**. The source stops 2024 at Selection Sunday; for other seasons NCAA tournament games are removed using the round each team reached.
- Variable definitions: [`data/codebook.md`](data/codebook.md).

The raw Kaggle file is not included in this repo. Download `cbb.csv` from Kaggle and save it as `data/raw/cbb_2013_2025_barttorvik_kaggle.csv` to rebuild the panel.

## Method

OLS of win % on the eight centered Four Factors, an NIL-era dummy, factor × era interactions and conference dummies, with standard errors clustered by team (Stock & Watson Ch. 4–8). The main test is a joint robust F-test that all eight interactions are zero.

## Reproduce

```
python3 scripts/01_build_data.py        # raw cbb.csv -> data/clean/ncaam_panel.csv
gretlcli -b scripts/02_analysis.inp     # regressions, F-tests, robustness -> output/tables
python3 scripts/03_figure_coefplot.py   # Figure 1 -> output/figures
```

Before running the gretl script, edit its `set workdir` line to this folder's path on your machine. Tested with gretl 2023c and 2024b.

## Repository layout

```
data/clean/ncaam_panel.csv     analysis dataset
data/codebook.md               variable definitions
scripts/                       build, analysis, figure
output/tables/                 table1_main.csv, results_log.txt
output/figures/                fig1_era_shift_coefplot.png
paper/                         final paper (PDF)
```

## AI use

Claude (Anthropic) assisted with topic brainstorming, data assembly, the gretl and Python scripts, a writing template, and updating draft numbers after the final runs. See the AI disclosure in the paper for details.
