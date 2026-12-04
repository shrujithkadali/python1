import pandas as pd
from analysis import (
    clean_matches, team_performance, toss_analysis, venue_analysis,
    top_players, head_to_head, season_matches
)

class IPLAnalyzer:
    def __init__(self, filename="matches.csv"):
        self.filename = filename
        self.raw_data = None
        self.data = None

    def load_data(self):
        try:
            self.raw_data = pd.read_csv(self.filename)
            self.data = clean_matches(self.raw_data)
            return True
        except FileNotFoundError:
            print(f"File not found: {self.filename}")
            print("Keep matches.csv in the same folder as main.py.")
            return False
        except pd.errors.EmptyDataError:
            print("The CSV file is empty.")
            return False
        except Exception as error:
            print("Could not load the dataset:", error)
            return False

    def overview(self):
        print("\\n--- DATASET OVERVIEW ---")
        print("Rows and columns:", self.raw_data.shape)
        print("\\nColumn names:")
        print(list(self.raw_data.columns))
        print("\\nData types:")
        print(self.raw_data.dtypes)
        print("\\nMissing values:")
        print(self.raw_data.isnull().sum())
        print("\\nSeasons covered:")
        print(sorted(self.data["season"].dropna().unique().tolist()))

    def team_report(self):
        print("\\n--- TEAM PERFORMANCE ---")
        print(team_performance(self.data).to_string(index=False))

    def toss_report(self):
        result = toss_analysis(self.data)
        print("\\n--- TOSS ANALYSIS ---")
        print("Matches with a winner :", result["matches"])
        print("Toss winner won       :", result["toss_won"])
        print("Toss winner lost      :", result["toss_lost"])
        print("Toss winner win %     : {:.2f}%".format(result["percentage"]))

    def venue_report(self):
        venue = input("Enter venue name: ").strip()
        result = venue_analysis(self.data, venue)
        if result is None:
            print("Venue not found or no decided matches at this venue.")
            print("Available venues:")
            for name in sorted(self.data["venue"].unique()):
                print("-", name)
            return
        print("\\nMatches with a winner :", result["matches"])
        print("Won batting first     : {} ({:.2f}%)".format(
            result["bat_wins"], result["bat_pct"]))
        print("Won fielding first    : {} ({:.2f}%)".format(
            result["field_wins"], result["field_pct"]))

    def player_report(self):
        print("\\n--- TOP 10 PLAYER OF THE MATCH WINNERS ---")
        print(top_players(self.data).to_string(index=False))

    def head_to_head_report(self):
        teams = sorted(set(self.data["team1"].dropna()) | set(self.data["team2"].dropna()))
        team_a = input("Enter first team: ").strip()
        team_b = input("Enter second team: ").strip()
        if team_a not in teams or team_b not in teams:
            print("Team not found. Please use one of these names:")
            print("\\n".join(teams))
            return
        if team_a == team_b:
            print("Please enter two different teams.")
            return
        result = head_to_head(self.data, team_a, team_b)
        print("\\nMatches played :", result["played"])
        print(f"{team_a} won :", result["a_won"])
        print(f"{team_b} won :", result["b_won"])
        print("No result      :", result["no_result"])

    def save_report(self):
        filename = input("Enter file name (e.g. summary.txt or summary.csv): ").strip()
        if not filename:
            print("File name cannot be empty.")
            return
        try:
            if filename.lower().endswith(".csv"):
                team_performance(self.data).to_csv(filename, index=False)
            else:
                with open(filename, "w", encoding="utf-8") as file:
                    file.write("IPL MATCH ANALYZER REPORT\\n")
                    file.write("=========================\\n\\n")
                    file.write("DATASET OVERVIEW\\n")
                    file.write(f"Rows: {self.raw_data.shape[0]}\\n")
                    file.write(f"Columns: {self.raw_data.shape[1]}\\n")
                    file.write("Seasons: " + ", ".join(
                        sorted(self.data["season"].dropna().unique().astype(str))
                    ) + "\\n\\n")
                    file.write("TEAM PERFORMANCE\\n")
                    file.write(team_performance(self.data).to_string(index=False))
                    file.write("\\n\\nTOSS ANALYSIS\\n")
                    toss = toss_analysis(self.data)
                    file.write(f"Matches with winner: {toss['matches']}\\n")
                    file.write(f"Toss winner won: {toss['toss_won']}\\n")
                    file.write(f"Toss winner lost: {toss['toss_lost']}\\n")
                    file.write(f"Toss winner win %: {toss['percentage']:.2f}%\\n\\n")
                    file.write("TOP 10 PLAYER OF THE MATCH\\n")
                    file.write(top_players(self.data).to_string(index=False))
                    file.write("\\n")
            print("Report saved to", filename)
        except OSError as error:
            print("Could not save report:", error)
