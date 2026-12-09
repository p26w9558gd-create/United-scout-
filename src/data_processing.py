import pandas as pd
from src.data_cleaning import create_matching_key
from src.data_cleaning import calculate_per_90


# Load the original dataset
def load_raw_data():
    performance = pd.read_csv("data/raw/player_seasons.csv")
    players = pd.read_csv("data/raw/players.csv")
    return performance, players


# Preparing the dataset for player matching
def prepare_dataset(performance, players):

    # Select the 2025/2026 season
    latest_season = performance[performance["season"] == 2526]

    # Extract birth years from Transfermarkt
    players["birth_year"] = pd.to_datetime(
        players["date_of_birth"], errors="coerce"
    ).dt.year

    return latest_season, players


# Match players using names and birth years
def match_players(latest_season, players):

    # Create matching keys for the performance dataset
    performance_keys = []

    for index, row in latest_season.iterrows():
        key = create_matching_key(
            row["player"], row["born"]
        )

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

    # Compare the matching keys
    for key in performance_keys:

        number_of_matches = transfermarkt_keys.count(key)

        if number_of_matches == 1:
            matched_players.append(key)

        elif number_of_matches > 1:
            ambiguous_players.append(key)

        else:
            unmatched_players.append(key)

    return matched_players, unmatched_players, ambiguous_players


# Now cheching if there are missing values in the selected columns
def check_missing_values(dataset, columns):
    total_rows = len(dataset)

    for column in columns:
        missing_values = dataset[column].isna().sum()

        missing_percentage = (
            missing_values / total_rows * 100
        )

        print(column, "Missing: ", missing_values, "Percentage: ", round(missing_percentage, 2), "%")


# Combine performance data and Transfermarkt data
def merge_datasets(
    latest_season,
    players,
    matched_players,
    performance_columns,
    transfermarkt_columns
):

    # Select relevant columns
    performance_data = latest_season[performance_columns].copy()
    transfermarkt_data = players[transfermarkt_columns].copy()

    # Create matching keys for the performance dataset
    performance_matching_keys = []

    for index, row in performance_data.iterrows():
        key = create_matching_key(
            row["player"], row["born"]
        )

        performance_matching_keys.append(key)

    performance_data["matching_key"] = performance_matching_keys

    # Extract birth years from Transfermarkt
    transfermarkt_data["birth_year"] = pd.to_datetime(
        transfermarkt_data["date_of_birth"],
        errors="coerce"
    ).dt.year

    # Create matching keys for Transfermarkt
    transfermarkt_matching_keys = []

    for index, row in transfermarkt_data.iterrows():
        key = create_matching_key(
            row["name"], row["birth_year"]
        )

        transfermarkt_matching_keys.append(key)

    transfermarkt_data["matching_key"] = transfermarkt_matching_keys

    # Keep players with unique matches
    matched_performance = performance_data[
        performance_data["matching_key"].isin(matched_players)
    ].copy()

    matched_transfermarkt = transfermarkt_data[
        transfermarkt_data["matching_key"].isin(matched_players)
    ].copy()

    # Merge the two datasets
    combined_data = pd.merge(
        matched_performance,
        matched_transfermarkt,
        on="matching_key",
        how="inner",
        validate="many_to_one"
    )

    return combined_data


# Handle players who represented multiple clubs
def handle_multiple_clubs(combined_data):

    # Find players with repeated player IDs
    duplicate_players = combined_data[
        combined_data["player_id"].duplicated(keep=False)
    ]

    duplicate_players = duplicate_players.sort_values("player_id")

    # Identify players who represented multiple teams
    different_team_players = []

    for player_id in duplicate_players["player_id"].unique():

        player_rows = duplicate_players[
            duplicate_players["player_id"] == player_id
        ]

        number_of_teams = player_rows["team"].nunique()

        if number_of_teams > 1:
            different_team_players.append(player_id)

    # Sort players by playing time
    sorted_data = combined_data.sort_values(
        "playing_time_min",
        ascending=False,
        kind="stable"
    )

    # Keep the row with the most playing time
    unique_players = sorted_data.drop_duplicates(
        subset="player_id",
        keep="first"
    ).copy()

    # Identify players with multiple teams
    multi_club_flags = []

    for index, row in unique_players.iterrows():

        if row["player_id"] in different_team_players:
            multi_club_flags.append(True)

        else:
            multi_club_flags.append(False)

    # Add the multi-club column
    unique_players["multi_club"] = multi_club_flags

    return unique_players


# Add performance statistics per 90 minutes
def add_per_90_stats(unique_players):

    # Create lists for FBref statistics
    goals_p90 = []
    assists_p90 = []

    # Calculate FBref statistics per 90 minutes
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

    # Add FBref statistics to the dataset
    unique_players["goals_p90"] = goals_p90
    unique_players["assists_p90"] = assists_p90

    # Create lists for SofaScore statistics
    dribbles_p90 = []
    crosses_p90 = []
    tackles_p90 = []
    interceptions_p90 = []

    # Calculate SofaScore statistics per 90 minutes
    for index, row in unique_players.iterrows():

        # Handle players who represented multiple clubs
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

    # Add SofaScore statistics to the dataset
    unique_players["dribbles_p90"] = dribbles_p90
    unique_players["crosses_p90"] = crosses_p90
    unique_players["tackles_p90"] = tackles_p90
    unique_players["interceptions_p90"] = interceptions_p90

    return unique_players


# Export the processed dataset
def export_dataset(unique_players):

    output_path = "data/processed/unitedscout_players.csv"

    unique_players.to_csv(output_path, index=False)

    print("\nDataset successfully exported to:")
    print(output_path)

    return output_path


# Verify the exported dataset
def verify_dataset(output_path):

    exported_data = pd.read_csv(output_path)

    print("\nVerification of exported dataset:")

    print("Dataset shape:", exported_data.shape)

    print(
        "Unique players:",
        exported_data["player_id"].nunique()
    )

    print(
        "Duplicated player IDs:",
        exported_data["player_id"].duplicated().sum()
    )

    print(
        "Missing market values:",
        exported_data["market_value_in_eur"].isna().sum()
    )

    print("\nThe first five players:")

    print(exported_data[[
        "player",
        "team",
        "position",
        "market_value_in_eur"
    ]].head().to_string(index=False))


# Main function for the data processing pipeline
def main():

    # Load datasets
    performance, players = load_raw_data()

    # Prepare the loaded dataset
    latest_season, players = prepare_dataset(performance, players)

    # Match players from the two datasets
    matched_players, unmatched_players, ambiguous_players = match_players(
        latest_season, players
    )

    # Display matching results
    print("\nMatching results using names and birth years:")

    total_keys = (
        len(matched_players)
        + len(unmatched_players)
        + len(ambiguous_players)
    )

    print("Total unique matching keys:", total_keys)
    print("Unique matches:", len(matched_players))
    print("Unmatched keys:", len(unmatched_players))
    print("Ambiguous matches:", len(ambiguous_players))

    if total_keys > 0:
        matching_percentage = len(matched_players) / total_keys * 100

        print("Matching percentage:", round(matching_percentage, 2), "%")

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

    # Checking Top 5 Leagues
    print("\nMissing values in Top 5: ")
    check_missing_values(latest_season, performance_columns)

    # Checking Transfermarkt
    print("\nMissing values in Transfermarkt: ")
    check_missing_values(players, transfermarkt_columns)

    # Combine the two datasets
    combined_data = merge_datasets(
        latest_season,
        players,
        matched_players,
        performance_columns,
        transfermarkt_columns
    )

    # Display the combined dataset shape
    print("\nCombined dataset shape:")
    print(combined_data.shape)

    # Handle players with multiple clubs
    unique_players = handle_multiple_clubs(combined_data)

    # Display the results
    print("\nUnique player IDs:")
    print(unique_players["player_id"].nunique())

    print("\nRemaining repeated player IDs:")
    print(unique_players["player_id"].duplicated().sum())

    print("\nRemoved rows:")
    print(len(combined_data) - len(unique_players))

    print("\nPlayers with multiple teams during season:")
    print(unique_players["multi_club"].value_counts())

    # Add performance statistics to the dataset
    unique_players = add_per_90_stats(unique_players)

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

    # Export the processed dataset
    output_path = export_dataset(unique_players)

    # Verify the exported dataset
    verify_dataset(output_path)


# Running the data processing pipeline
if __name__ == "__main__":
    main()


