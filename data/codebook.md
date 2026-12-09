# Codebook: data/clean/ncaam_panel.csv

One row per NCAA D1 men's basketball team per season. Source: Barttorvik via the Kaggle "College Basketball Dataset" (cbb.csv).

| Variable | Definition | Source column |
|---|---|---|
| team | School name (Barttorvik spelling) | TEAM |
| team_id | Numeric team code, used to cluster SEs | built |
| conf | Conference abbreviation that season | CONF |
| year | Season, spring year (2016 = 2015-16) | YEAR |
| nil | 1 if season is 2022–2025 (NIL/portal era), 0 if 2016–2019 | built |
| power | 1 if ACC, Big Ten, Big 12, SEC, Pac-12 or Big East | built |
| no_postseason | 1 for 2024 (used for the drop-2024 sensitivity check) | built |
| games | Games vs. D1 opponents before the NCAA tournament | G minus NCAA games |
| wins | Wins vs. D1 opponents before the NCAA tournament | W minus NCAA wins |
| **winpct** | **Outcome:** 100 × wins / games (pre-NCAA tournament) | built |
| games_all, wins_all | Season-end games and wins as in the source (2024 already stops at Selection Sunday) | G, W |
| winpct_all | Season-end win % (original outcome, Table 1 column 5) | built |
| ncaa_team | 1 if the team made the NCAA tournament | built |
| ncaa_round | Furthest NCAA round reached (R68 ... Champions) | POSTSEASON |
| efg_o | Effective FG% (offense): (FG + 0.5×3P)/FGA | EFG_O |
| efg_d | Effective FG% allowed (defense) | EFG_D |
| tov_o | Turnover rate committed, per 100 possessions | TOR |
| tov_d | Turnover rate forced (opponent turnovers per 100 possessions) | TORD |
| orb_o | Offensive rebound rate | ORB |
| orb_d | Offensive rebound rate allowed | DRB |
| ftr_o | Free throw rate: FTA/FGA × 100 | FTR |
| ftr_d | Free throw rate allowed | FTRD |
| fg3_o | 3-point FG% (offense) | 3P_O |
| fg3_d | 3-point FG% allowed | 3P_D |
| tempo | Adjusted tempo, possessions per 40 minutes | ADJ_T |

**Expected signs:** positive for efg_o, orb_o, ftr_o, tov_d; negative for efg_d, tov_o, orb_d, ftr_d.

**Built in gretl:** `n_<factor>` = factor × nil (era interactions).
