import pandas as pd
import numpy as np

# Standardize historical team names so the same franchise is not split
# across old and current names in the summary.
TEAM_ALIASES = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
}

def clean_matches(data):
    """Return a cleaned copy of the matches DataFrame."""
    df = data.copy()

    # Remove accidental spaces and standardize text columns.
    text_columns = df.select_dtypes(include="object").columns
    for column in text_columns:
        df[column] = df[column].map(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    # Normalize team names consistently in every team-related column.
    team_columns = ["team1", "team2", "toss_winner", "winner"]
    for column in team_columns:
        df[column] = df[column].replace(TEAM_ALIASES)

    # Normalize season values as strings, preserving labels such as 2007/08.
    df["season"] = df["season"].astype("string").str.strip()

    # Venue names are trimmed; missing venue/city values get a clear label.
    df["venue"] = df["venue"].fillna("Unknown Venue").str.strip()
    df["city"] = df["city"].fillna("Unknown").str.strip()

    # Missing awards/winners are meaningful for abandoned/no-result matches.
    # Keep them missing rather than inventing values.
    df["player_of_match"] = df["player_of_match"].fillna("No award")
    df["winner"] = df["winner"].replace("", pd.NA)
    df["method"] = df["method"].fillna("Not applicable")

    return df


def team_performance(df):
    teams = sorted(set(df["team1"].dropna()) | set(df["team2"].dropna()))
    rows = []
    for team in teams:
        played = df[(df["team1"] == team) | (df["team2"] == team)]
        decided = played[played["winner"].notna()]
        won = np.count_nonzero(decided["winner"].to_numpy() == team)
        percentage = (won / len(decided) * 100) if len(decided) else 0
        rows.append({
            "Team": team,
            "Played": len(played),
            "Won": int(won),
            "Win %": round(percentage, 2),
            "Decided matches": len(decided)
        })
    return pd.DataFrame(rows).sort_values(
        ["Won", "Team"], ascending=[False, True]
    ).reset_index(drop=True)


def toss_analysis(df):
    decided = df[df["winner"].notna() & df["toss_winner"].notna()]
    toss_won = int(np.count_nonzero(decided["winner"].to_numpy() == decided["toss_winner"].to_numpy()))
    toss_lost = len(decided) - toss_won
    percentage = toss_won / len(decided) * 100 if len(decided) else 0
    return {
        "matches": len(decided),
        "toss_won": toss_won,
        "toss_lost": toss_lost,
        "percentage": percentage
    }


def venue_analysis(df, venue):
    selected = df[
        (df["venue"].str.casefold() == venue.strip().casefold())
        & df["winner"].notna()
    ].copy()

    if selected.empty:
        return None

    # The toss decision identifies which team chose to bat/field first.
    selected["batting_first"] = selected.apply(
        lambda row: row["toss_winner"]
        if row["toss_decision"] == "bat"
        else (
            row["team2"] if row["toss_winner"] == row["team1"]
            else row["team1"]
        ),
        axis=1
    )
    selected["fielding_first"] = selected.apply(
        lambda row: row["team2"]
        if row["batting_first"] == row["team1"]
        else row["team1"],
        axis=1
    )

    bat_first_wins = int((selected["winner"] == selected["batting_first"]).sum())
    field_first_wins = int((selected["winner"] == selected["fielding_first"]).sum())
    total = len(selected)
    return {
        "matches": total,
        "bat_wins": bat_first_wins,
        "field_wins": field_first_wins,
        "bat_pct": bat_first_wins / total * 100,
        "field_pct": field_first_wins / total * 100
    }


def top_players(df, limit=10):
    return (
        df[df["player_of_match"] != "No award"]["player_of_match"]
        .value_counts()
        .head(limit)
        .rename_axis("Player")
        .reset_index(name="Awards")
    )


def head_to_head(df, team_a, team_b):
    mask = (
        ((df["team1"] == team_a) & (df["team2"] == team_b))
        | ((df["team1"] == team_b) & (df["team2"] == team_a))
    )
    games = df[mask]
    decided = games[games["winner"].notna()]
    return {
        "played": len(games),
        "a_won": int((decided["winner"] == team_a).sum()),
        "b_won": int((decided["winner"] == team_b).sum()),
        "no_result": int(games["winner"].isna().sum())
    }


def season_matches(df):
    return (
        df.groupby("season", dropna=False)
        .size()
        .rename("Matches")
        .reset_index()
        .sort_values("season")
    )
