import pandas as pd
from src.data_cleaning import clean_name

# Load the two datasets
performance = pd.read_csv("data/raw/player_seasons.csv")
players = pd.read_csv("data/raw/players.csv")

# Select the 2025/2026 season
latest_season = performance[performance["season"] == 2526]

# Create lists of player names
performance_names = latest_season["player"].dropna().unique().tolist()
transfermarkt_names = players["name"].dropna().tolist()

# Create a list of cleaned Transfermarkt names
cleaned_transfermarkt_names = []

for name in transfermarkt_names:

    cleaned_name = clean_name(name)
    cleaned_transfermarkt_names.append(cleaned_name)

# Create empty lists
matched_players = []
unmatched_players = []

# Compare cleaned player names
for name in performance_names:

    cleaned_name = clean_name(name)

    if cleaned_name in cleaned_transfermarkt_names:
        matched_players.append(name)

    else:
        unmatched_players.append(name)

# Display matching results
print("\nMatching results after data cleaning:")
print("Total unique player names:", len(performance_names))
print("Matched names:", len(matched_players))
print("Unmatched names:", len(unmatched_players))

# Calculate matching percentage
matching_percentage = len(matched_players) / len(performance_names) * 100

print("Matching percentage:", round(matching_percentage, 2), "%")

# Display examples of unmatched names
print("\nExamples of unmatched names:")

for name in unmatched_players[:20]:
    print(name)