
import pandas as pd
from src.data_cleaning import clean_name

# Load the two datasets
performance = pd.read_csv("data/raw/player_seasons.csv")
players = pd.read_csv("data/raw/players.csv")

# Select the 2025/2026 season
latest_season = performance[performance["season"] == 2526]

# Extract birth years from Transfermarkt
players["birth_year"] = pd.to_datetime(
    players["date_of_birth"], errors="coerce"
).dt.year

# Create a function for combining names and birth years
def create_matching_key(name, birth_year):

    if pd.isna(name) or pd.isna(birth_year):
        return None

    cleaned_name = clean_name(name)

    birth_year = int(birth_year)

    matching_key = cleaned_name + "_" + str(birth_year)

    return matching_key


# Create matching keys for the performance dataset
performance_keys = []

for index, row in latest_season.iterrows():

    key = create_matching_key(row["player"], row["born"])

    if key is not None:

        if key not in performance_keys:
            performance_keys.append(key)


# Create matching keys for Transfermarkt
transfermarkt_keys = []

for index, row in players.iterrows():

    key = create_matching_key(
        row["name"], row["birth_year"]
    )

    if key is not None:
        transfermarkt_keys.append(key)


# Create lists for the matching results
matched_players = []
unmatched_players = []
ambiguous_players = []

# Compare names and birth years
for key in performance_keys:

    number_of_matches = transfermarkt_keys.count(key)

    if number_of_matches == 1:
        matched_players.append(key)

    elif number_of_matches > 1:
        ambiguous_players.append(key)

    else:
        unmatched_players.append(key)


# Display the results
print("\nMatching results using names and birth years:")

print("Total unique matching keys:", len(performance_keys))
print("Unique matches:", len(matched_players))
print("Unmatched keys:", len(unmatched_players))
print("Ambiguous matches:", len(ambiguous_players))

# Calculate the matching percentage
if len(performance_keys) > 0:

    matching_percentage = (
        len(matched_players) / len(performance_keys) * 100
    )

    print("Matching percentage:", round(matching_percentage, 2), "%")


# Display examples of matched players
print("\nExamples of matched players:")

for key in matched_players[:10]:
    print(key)


# Display examples of unmatched players
print("\nExamples of unmatched players:")

for key in unmatched_players[:10]:
    print(key)







# Display ambiguous matches
print("\nAmbiguous matches:")

for key in ambiguous_players:
    print(key)





# Investigate ambiguous matches
print("\nDetails of ambiguous matches:")

for key in ambiguous_players:

    print("\nMatching key:", key)

    print("Top 5 Football:")

    for index, row in latest_season.iterrows():

        player_key = create_matching_key(
            row["player"], row["born"]
        )

        if player_key == key:

            print(row["player"], row["team"])

    print("Transfermarkt:")

    for index, row in players.iterrows():

        player_key = create_matching_key(
            row["name"], row["birth_year"]
        )

        if player_key == key:

            print(
                row["player_id"],
                row["name"],
                row["date_of_birth"],
                row["current_club_name"],
                row["market_value_in_eur"]
            )

