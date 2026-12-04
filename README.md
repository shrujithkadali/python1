# IPL Match Analyzer

A menu-driven Python application that studies IPL match data to examine whether winning the toss is associated with winning the match. It also analyses teams, venues, Player of the Match awards, head-to-head records, and season-wise match counts.

## Dataset used

This project uses `matches.csv` from the IPL Complete Dataset archive. The archive supplied for this project also contained `deliveries.csv`, but the required analyses can be completed from `matches.csv`; deliveries are not required by the current menu.

- Matches: 1,095 rows
- Columns: 20
- Seasons: 2007/08, 2009, 2009/10, 2011–2019, 2020/21, 2021–2024 (17 season labels)
- Original columns: `id`, `season`, `city`, `date`, `match_type`, `player_of_match`, `venue`, `team1`, `team2`, `toss_winner`, `toss_decision`, `winner`, `result`, `result_margin`, `target_runs`, `target_overs`, `super_over`, `method`, `umpire1`, `umpire2`.

Missing values found in the original file include 51 city values, 5 Player of the Match values, 5 winner values, 19 result-margin values, 3 target-runs values, 3 target-overs values, and 1,074 method values. Missing winner/award values are retained as missing or labelled "No award" because no result/award should not be invented. City and venue gaps are labelled clearly; the method field is labelled "Not applicable" where blank.

## Team-name cleaning

The following historical names are standardized to the later franchise names to avoid splitting their records:
- Delhi Daredevils → Delhi Capitals
- Kings XI Punjab → Punjab Kings
- Royal Challengers Bangalore → Royal Challengers Bengaluru
- Rising Pune Supergiants → Rising Pune Supergiant

This affects how historical franchise records are grouped, so interpret team totals with this normalization in mind.

## Features

1. Dataset overview: dimensions, columns, data types, missing values and seasons.
2. Team performance: matches played, matches won and win percentage.
3. Toss analysis: toss winners who won/lost among matches with a recorded winner.
4. Venue analysis: winning results when batting first versus fielding first.
5. Top 10 Player of the Match award winners.
6. Head-to-head record between two teams, including no-results.
7. Three Matplotlib charts.
8. Save a text report or team-performance CSV.

Win percentage uses decided matches (matches with a recorded winner) for the team's denominator. "Played" still counts all appearances. Toss percentages exclude matches without a recorded winner.

## Charts

### 1. Wins by each team — Bar chart
Compares the number of wins recorded by each normalized team. The x-axis shows matches won and the y-axis shows team names. This makes it easy to compare team win totals.

### 2. Toss winner result — Pie chart
Shows the share of decided matches in which the toss-winning team also won the match, compared with matches in which it did not. This directly addresses the main project question. It shows association, not causation.

### 3. Matches played per season — Line chart
Shows the number of matches in each season label. The x-axis represents the IPL season and the y-axis represents the number of matches. Season labels such as `2007/08` and `2020/21` are kept as labels rather than converted to numbers.

Charts are displayed and saved as PNG files in the `charts/` folder when option 7 is selected.

## Requirements

- Python 3.9 or later
- pandas
- numpy
- matplotlib

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to run

Keep `matches.csv`, `main.py`, `analysis.py`, `charts.py`, and `ipl_analyzer.py` in the same folder.

```bash
python main.py
```

Choose an option from the menu. For venue analysis, enter a venue exactly as it appears in the cleaned dataset. For head-to-head analysis, use one of the team names displayed in the team report.

## Project structure

```text
IPL_Match_Analyzer/
├── matches.csv
├── main.py
├── analysis.py
├── charts.py
├── ipl_analyzer.py
├── requirements.txt
├── README.md
└── charts/
```

## Conclusion

The dataset can be used to calculate how often the toss winner also wins. The percentage should be interpreted carefully: match outcomes are influenced by many factors, including team strength, venue, conditions and match circumstances. The analysis describes historical results and does not prove that the toss causes a win.
