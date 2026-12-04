from ipl_analyzer import IPLAnalyzer
from charts import show_charts

def show_menu():
    print("\\n===== IPL MATCH ANALYZER =====")
    print("1. Dataset overview")
    print("2. Team performance")
    print("3. Toss analysis")
    print("4. Venue analysis")
    print("5. Top Player of the Match winners")
    print("6. Head-to-head record")
    print("7. Show charts")
    print("8. Save report")
    print("0. Exit")

def main():
    analyzer = IPLAnalyzer("matches.csv")
    if not analyzer.load_data():
        return

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:
            choice = int(choice)
        except ValueError:
            print("Invalid input. Please enter a number from 0 to 8.")
            continue

        if choice == 1:
            analyzer.overview()
        elif choice == 2:
            analyzer.team_report()
        elif choice == 3:
            analyzer.toss_report()
        elif choice == 4:
            analyzer.venue_report()
        elif choice == 5:
            analyzer.player_report()
        elif choice == 6:
            analyzer.head_to_head_report()
        elif choice == 7:
            show_charts(analyzer.data)
        elif choice == 8:
            analyzer.save_report()
        elif choice == 0:
            print("Thank you for using IPL Match Analyzer.")
            break
        else:
            print("Invalid input. Please enter a number from 0 to 8.")

if __name__ == "__main__":
    main()
