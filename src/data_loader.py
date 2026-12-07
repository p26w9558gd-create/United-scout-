import pandas as pd
from src.data_cleaning import create_matching_key


# Load the two datasets
performance = pd.read_csv("data/raw/player_seasons.csv")
players = pd.read_csv("data/raw/players.csv")


# Select the 2025/2026 season
latest_season = performance[performance["season"] == 2526]


# Extract birth years from Transfermarkt
players["birth_year"] = pd.to_datetime(
    players["date_of_birth"], errors="coerce"
).dt.year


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


# Selecting relevant columns from the dataset with Top 5 Leagues
performance_columns = [
    # useful player information
    "player",
    "born",
    "age",
    "nation",
    "team",
    "league",
    "season",
    "pos",
    "playing_time_min",

    # Attacking Stats
    "fb_gls",
    "fb_ast",
    "np_xg_p90",
    "xa_p90",
    "shots_p90",
    "ss_successfulDribbles",

    # Creative and passing stats
    "key_passes_p90",
    "ss_accurateCrosses",
    "ss_accuratePassesPercentage",

    # Defensive Stats
    "ss_tackles",
    "ss_interceptions",
    "ss_aerialDuelsWonPercentage",
    "ss_groundDuelsWonPercentage",

    # Physical stats
    "ss_topSpeed",

    # Playing time
    "ss_minutesPlayed"
]

# Selecting relevant columns from Tranfermarkt

transfermarkt_columns = [
    # Player id
    "player_id",
    "name",
    "date_of_birth",

    # Characteristics
    "position",
    "sub_position",
    "foot",
    "height_in_cm",
    "current_club_name",

    # Financial Informastion about the player
    "market_value_in_eur",
    "contract_expiration_date"

]


# Now cheching if there are missing values in the selected columns
def check_missing_values(dataset, columns):
    total_rows = len(dataset)
    for column in columns:
        missing_values = dataset[column].isna().sum()

        missing_percentage = (
            missing_values/total_rows * 100
        )
        print(column, "Missing: ", missing_values, "Percentage: ", round(missing_percentage,2), "%" )

# Checking Top 5 Leagues
print("\nMissing values in Top 5: ")
check_missing_values(latest_season, performance_columns)

# Checking Transfermarkt
print("\nMissing values in Transfermarkt: ")
check_missing_values(players, transfermarkt_columns)


