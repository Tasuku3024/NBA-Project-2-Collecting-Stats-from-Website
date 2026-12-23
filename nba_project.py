import pandas as pd

url = "https://www.basketball-reference.com/leagues/NBA_2026_per_game.html"

tables = pd.read_html(url)

nba_stats = tables[0]

nba_statistics = nba_stats[nba_stats['Player'] != 'Player']

nba_statistics = nba_statistics.drop_duplicates(subset = ["Player"])

print(nba_statistics.head())

nba_statistics.to_csv("nba_stats.csv", index=False)
