import pandas as pd
from src.data_cleaning import create_matching_key
from src.data_cleaning import calculate_per_90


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


# Creating copies of the selected columns before trying to merge
performance_data = latest_season[performance_columns].copy()
transfermarkt_data = players[transfermarkt_columns].copy()

# Creating matching keys for each of the performance rows

performance_matching_keys = []

for index, row in performance_data.iterrows():
    key = create_matching_key(row["player"], row["born"])
    performance_matching_keys.append(key)

# Matching Keys as a new column
performance_data["matching_key"]= performance_matching_keys


# getting the exact birth year from Transfermarkt
transfermarkt_data["birth_year"] = pd.to_datetime(
    transfermarkt_data["date_of_birth"],
    errors = "coerce"
).dt.year

# Matching keys for transfermarkt rows
transfermarkt_matching_keys = []

for index, row in transfermarkt_data.iterrows():
    key = create_matching_key(
        row["name"], row["birth_year"]
    )
    transfermarkt_matching_keys.append(key)

# Matching keys as a new column
transfermarkt_data["matching_key"] = transfermarkt_matching_keys

# Display matching keys Top 5
print("\nPerformance dataset matching keys: ")

print(
    performance_data[
        ["player", "born", "matching_key"]
    ].head(10)
)

# Display matching keys Transfermarkt
print(
    transfermarkt_data[
        ["name", "birth_year", "matching_key"]
    ].head(10)
)

# Display dataset dimensions
print("\nPerformance dataset shape: ")
print(performance_data.shape)

print("\nTransfermarkt datset shape: ")
print(transfermarkt_data.shape)


# Keep only unique match performance rows
matched_performance = performance_data [
    performance_data["matching_key"].isin(matched_players)
].copy()

# Keep the only unique match Transfermarkt
matched_transfermarkt = transfermarkt_data [
    transfermarkt_data["matching_key"].isin(matched_players)
].copy()

# Printing the filtered dataset dimensions
print("\nMatched performance dataset shape: ")
print(matched_performance.shape)

print("\nMatched Transfermarkt dataset shape: ")
print(matched_transfermarkt.shape)

# Merging the datasets
combined_data = pd.merge(
    matched_performance,
    matched_transfermarkt,
    on= "matching_key",
    how = "inner", # only keep rows witch apears in both datasets
    validate = "many_to_one" # checks if each key only apears once
)

print(
    combined_data[
        [
            "player",
            "name",
            "team",
            "current_club_name",
            "age",
            "pos",
            "market_value_in_eur"
        ]
    ].head(15).to_string(index=False)
)

#Checking the test results
# Checking the dupes in the dataset
print("\nCombined dataset shape: ")
print(combined_data.shape)

# unique player ID
print("\nUnique player id: ")
print(combined_data["player_id"].nunique())

# completely identical rows
print("\nIdentical duplicated rows: ")
print(combined_data.duplicated().sum())

# Finding the players that has multiple rows
duplicate_players = combined_data[
    combined_data["player_id"].duplicated(keep=False)
]

# Rows belonging to the repeated player ID
print("\nRows with repeated player IDs: ")
print(len(duplicate_players))

# counting players with multiple rows
print("\nPlayers with multiple rows: ")
print(duplicate_players["player_id"].nunique())

# sorting by ID
duplicate_players = duplicate_players.sort_values("player_id")

print("\nExamples of players with multiple rows: ")

print(duplicate_players[[
    "player_id",
    "player",
    "team",
    "league",
    "playing_time_min",
    "fb_gls",
    "fb_ast"
      ]
      ].head(30).to_string(index=False))

# Looks like the duplicated players are players who represented multiple club that season

# Checking if the player IDs belong to different teams
different_team_players = []
same_team_players = []

for player_id in duplicate_players["player_id"].unique():
    player_rows = duplicate_players[
        duplicate_players["player_id"]==player_id
    ]
    number_of_teams = player_rows["team"].nunique()

    if number_of_teams > 1:
        different_team_players.append(player_id)

    else:
        same_team_players.append(player_id)

# Printing the results
print("\nPlayers with different teams: ")
print(len(different_team_players))

print("\nPlayers with same team: ")
print(len(same_team_players))

# the results show that all players were playing for multiple teams, we choose to use the club with the most minutes

# Sorting players by playing time
sorted_data = combined_data.sort_values(
    "playing_time_min",
    ascending = False, # Most to least minutes
    kind = "stable", # keeps the same order if same minutes
)

# Keeping the row with the most playing time for each player
unique_players = sorted_data.drop_duplicates(
    subset = "player_id", # using ID to identify dupes
    keep = "first" #keeping the first row
).copy()

# Printing dataset dimesions
print("\nUnique player IDs: ")
print(unique_players["player_id"].nunique())

print("\nRemaining repeated player IDs: ")
print(unique_players["player_id"].duplicated().sum())

# Printing how many rows removed
print("\nRemoved Rows: ")
print(len(combined_data)-len(unique_players))



# Checking for missing values in the combined dataset
print("\nMissing values in the combined dataset: ")

check_missing_values(unique_players, unique_players.columns)


# Moving on to Positions

# Checking the different position columns
position_columns = [
    "pos",
    "position",
    "sub_position"
]

#printing the unique position
for column in position_columns:
    print("\nPosition column: ", column)

    print("\nUnique positions: ")
    print(unique_players[column].unique())

    print("\nNumber of players per position: ")
    print(unique_players[column].value_counts())


# checking the relationship between main and detailed position
main_positions = unique_players["position"].unique()

for main_position in main_positions:
    # select players with main position
    position_players = unique_players[unique_players["position"]==main_position]
    # print the main position
    print("\nMain position: ", main_position)
    # print number of players
    print("Number of players: ", len(position_players))
    # print detailed positions
    print("\nDetailed positions: ")
    print(position_players["sub_position"].value_counts())


# Investigate playing minutes from the different sources
minutes_columns = [
    "playing_time_min",
    "ss_minutesPlayed"
]

for column in minutes_columns:
    print("\nPlaying time column: ", column)

    print("\nSummary statistics: ")
    print(unique_players[column].describe())

    print("\nMissing Values: ")
    print(unique_players[column].isna().sum())

    print("\nPlayers with 0 or negative Minutes: ")
    print( (unique_players[column]<=0).sum() )

# Comparing playing minutes from different sources
print("\nComparison of playing minutes:")
print(unique_players[[
    "player",
    "team",
    "playing_time_min",
    "ss_minutesPlayed"
      ]].head(20).to_string(index = False) )

# Also check in this dataset if players have multiple teams
print("\nStatistics for players with multiple teams: ")

comparison_columns = [
    "player",
    "team",
    "playing_time_min",
    "ss_minutesPlayed",
    "ss_successfulDribbles",
    "ss_accurateCrosses",
    "ss_tackles",
    "ss_interceptions"
]

print(duplicate_players[
    comparison_columns
      ].head(20).to_string(index=False))


# Identify players with multiple teams during the season
multi_club_flags = []

for index, row in unique_players.iterrows():
    if row["player_id"] in different_team_players:
        multi_club_flags.append(True)
    else:
        multi_club_flags.append(False)

# Adding the new column to the dataset
unique_players["multi_club"] = multi_club_flags

# Printing Results
print("\nPlayers with multiple teams during season:")
print(unique_players["multi_club"].value_counts())

# Creating a list for FBref statistics per 90 minutes
goals_p90 = []
assists_p90 = []

# calculating goals and assists per 90 minutes
for index, row in unique_players.iterrows():
    goals = calculate_per_90(
        row["fb_gls"],
        row["playing_time_min"]
    )

    assists = calculate_per_90(
        row["fb_ast"],
        row["playing_time_min"]
    )

    goals_p90.append(goals)
    assists_p90.append(assists)

# Adding the calculated stats to the dataset
unique_players["goals_p90"] = goals_p90
unique_players["assists_p90"] = assists_p90

# print calculated stats
print("\nFBref statistics per 90 minutes:")
print(unique_players[[
    "player",
    "playing_time_min",
    "fb_gls",
    "goals_p90",
    "fb_ast",
    "assists_p90"
]].head(20).to_string(index=False))

# Creating list for SofaScore stats per 90 minutes
dribbles_p90 = []
crosses_p90 = []
tackles_p90 = []
interceptions_p90 = []

# Calculate SofaScore stats per 90 min
for index, row in unique_players.iterrows():
    # Handles the players with multiple teams
    if row["multi_club"]:
        dribbles_p90.append(None)
        crosses_p90.append(None)
        tackles_p90.append(None)
        interceptions_p90.append(None)
    else:
        dribbles = calculate_per_90(
            row["ss_successfulDribbles"],
            row["ss_minutesPlayed"]
        )

        crosses = calculate_per_90(
            row["ss_accurateCrosses"],
            row["ss_minutesPlayed"]
        )

        tackles = calculate_per_90(
            row["ss_tackles"],
            row["ss_minutesPlayed"]
        )

        interceptions = calculate_per_90(
            row["ss_interceptions"],
            row["ss_minutesPlayed"]
        )

        dribbles_p90.append(dribbles)
        crosses_p90.append(crosses)
        tackles_p90.append(tackles)
        interceptions_p90.append(interceptions)

# Adding the calculated stats to the dataset
unique_players["dribbles_p90"] = dribbles_p90
unique_players["crosses_p90"] = crosses_p90
unique_players["tackles_p90"] = tackles_p90
unique_players["interceptions_p90"] = interceptions_p90

# Printing the calculated stats
print("\nSofaScore statistics per 90 minutes: ")

print(unique_players[[
    "player",
    "multi_club",
    "ss_minutesPlayed",
    "dribbles_p90",
    "crosses_p90",
    "tackles_p90",
    "interceptions_p90"
]].head(20).to_string(index=False))

# List of calculated performance stats
p90_columns = [
    "goals_p90",
    "assists_p90",
    "dribbles_p90",
    "crosses_p90",
    "tackles_p90",
    "interceptions_p90"
]

# checking for missing value in calculated columns
print("\nMissing values in P90 stats: ")

check_missing_values(
    unique_players,
    p90_columns
)

# Selecting players with multiple teams
multi_club_players = unique_players[
    unique_players["multi_club"] == True
]

# Checking missing values for players
print("\nP90 statistics for players with multiple teams: ")

check_missing_values(
    multi_club_players,
    p90_columns
)

# Printing final dataset shape
print("\nDataset shape after P90 calculations: ")
print(unique_players.shape)

print("\nNumber of unique players: ")
print(unique_players["player_id"].nunique())


# Inspecting the data types in the combined dataset
print("\nFinal dataset columns and data types: ")
for column in unique_players.columns:
    print(column, "| Data type: ", unique_players[column].dtype)

# Exporting The Processed Dataset
output_path = "data/processed/unitedscout_players.csv"
unique_players.to_csv(output_path, index=False)

print("\nDataset successfully exported to: ")
print(output_path)

#Now that the dataset is exported to the folder Processed!
# Loading the exported dataset for verification
exported_data = pd.read_csv(output_path)
print("\nVerification of exported dataset: ")
print("dataset shape: ", exported_data.shape)
print("Unique players: ", exported_data["player_id"].nunique())
print("Duplicated player IDs: ", exported_data["player_id"].duplicated().sum())
print("Missing market values: ", exported_data["market_value_in_eur"].isna().sum())
print("\nThe first five players: ")
print(exported_data[
          ["player",
           "team",
           "position",
           "market_value_in_eur",]].head().to_string(index=False))
