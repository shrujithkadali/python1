import os
import matplotlib.pyplot as plt
from analysis import team_performance, toss_analysis, season_matches

def show_charts(df, output_dir="charts"):
    os.makedirs(output_dir, exist_ok=True)

    # 1. Bar chart: wins by team
    teams = team_performance(df).sort_values("Won")
    plt.figure(figsize=(12, 7))
    plt.barh(teams["Team"], teams["Won"])
    plt.title("IPL Matches Won by Each Team")
    plt.xlabel("Matches Won")
    plt.ylabel("Team")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "wins_by_team.png"), dpi=150)
    plt.show()
    plt.close()

    # 2. Pie chart: toss winner won/lost
    toss = toss_analysis(df)
    plt.figure(figsize=(7, 7))
    plt.pie(
        [toss["toss_won"], toss["toss_lost"]],
        labels=["Toss winner won", "Toss winner lost"],
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Did the Toss Winner Win the Match?")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "toss_winner_result.png"), dpi=150)
    plt.show()
    plt.close()

    # 3. Line chart: matches per season
    seasons = season_matches(df)
    plt.figure(figsize=(12, 6))
    plt.plot(seasons["season"].astype(str), seasons["Matches"], marker="o")
    plt.title("IPL Matches Played in Each Season")
    plt.xlabel("IPL Season")
    plt.ylabel("Number of Matches")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "matches_per_season.png"), dpi=150)
    plt.show()
    plt.close()
