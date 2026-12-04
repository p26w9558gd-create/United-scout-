import pandas as pd

# Load the two datasets
performance = pd.read_csv("data/raw/player_seasons.csv")
players = pd.read_csv("data/raw/players.csv")

# Select the 2025/2026 season
latest_season = performance[performance["season"] == 2526]

# Create lists of player names
performance_names = latest_season["player"].dropna().unique().tolist()
transfermarkt_names = players["name"].dropna().tolist()

# Create empty lists
matched_players = []
unmatched_players = []

# Compare player names
for name in performance_names:

    if name in transfermarkt_names:
        matched_players.append(name)

    else:
        unmatched_players.append(name)

# Display matching results
print("\nMatching results:")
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