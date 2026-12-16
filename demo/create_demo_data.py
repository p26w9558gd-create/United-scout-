import pandas as pd
from src.scouting import calculate_suitability_score, rank_players, filter_players



# Create synthetic player data
demo_players = [
    ["Oliver Smith", 22, 15000000, 2400, 3.5, 2.8, 0.35, 85, 1.2, 0.8, 55, 50],
    ["Lucas Martin", 25, 25000000, 2100, 2.8, 2.2, 0.25, 82, 1.8, 1.2, 60, 55],
    ["Noah Jensen", 20, 8000000, 1800, 2.5, 2.0, 0.20, 80, 2.0, 1.5, 62, 58],
    ["Hugo Silva", 28, 35000000, 2700, 0.8, 0.5, 0.05, 78, 4.0, 3.0, 80, 75],
    ["Daniel Rossi", 21, 5000000, 450, 4.0, 3.5, 0.40, 90, 2.0, 1.5, 65, 60],
    ["Oscar Berg", 23, 20000000, 2000, 2.0, 1.5, 0.15, 81, 2.5, 2.0, 68, 65]
]

# Creating a List for player records
player_records = []

# Convert each player into a dictionary
for player in demo_players:
    player_record = {
        "player": player[0],
        "age": player[1],
        "market_value_in_eur": player[2],
        "playing_time_min": player[3],
        "position": "Defender",
        "sub_position": "Left-Back",
        "multi_club": False,
        "crosses_p90": player[4],
        "dribbles_p90": player[5],
        "xa_p90": player[6],
        "ss_accuratePassesPercentage": player[7],
        "tackles_p90": player[8],
        "interceptions_p90": player[9],
        "ss_groundDuelsWonPercentage": player[10],
        "ss_aerialDuelsWonPercentage": player[11]
    }
    player_records.append(player_record)

# Creating additional players in different positions
additional_players= [
["Alex Wilson", 23, 18000000, 2500, "Attack", "Centre-Forward"],
    ["Leo Garcia", 27, 40000000, 2800, "Attack", "Centre-Forward"],
    ["Emil Hansen", 19, 10000000, 1600, "Attack", "Centre-Forward"],
    ["Adam Brown", 24, 12000000, 2200, "Midfield", "Central Midfield"],
    ["William Davis", 29, 35000000, 2600, "Midfield", "Central Midfield"],
    ["Benjamin Olsen", 21, 9000000, 1900, "Midfield", "Central Midfield"],
    ["Oscar Miller", 26, 7000000, 3000, "Goalkeeper", "Goalkeeper"],
    ["James Taylor", 30, 15000000, 2900, "Goalkeeper", "Goalkeeper"]
]

# adding these players to the player records
for additional_player in additional_players:
    player_record = {
        "player": additional_player[0],
        "age": additional_player[1],
        "market_value_in_eur": additional_player[2],
        "playing_time_min": additional_player[3],
        "position": additional_player[4],
        "sub_position": additional_player[5],
        "multi_club": False
    }
    player_records.append(player_record)

# Converting the records into a Dataframe
players = pd.DataFrame(player_records)

# Create synthetic goalscoring statistics
goalscoring_stats = {
    "Alex Wilson": [0.55, 0.50, 3.2, 60],
    "Leo Garcia": [0.85, 0.75, 4.5, 75],
    "Emil Hansen": [0.35, 0.40, 2.8, 45]
}

# Add goalscoring statistics to the forwards
for player_name in goalscoring_stats:
    statistics = goalscoring_stats[player_name]

    players.loc[players["player"] == player_name, "goals_p90"] = statistics[0]
    players.loc[players["player"] == player_name, "np_xg_p90"] = statistics[1]
    players.loc[players["player"] == player_name, "shots_p90"] = statistics[2]
    players.loc[players["player"] == player_name, "ss_aerialDuelsWonPercentage"] = statistics[3]


# Add general player information
players["player_id"] = range(1, len(players) + 1)
players["name"] = players["player"]
players["season"] = 2526
players["born"] = 2026 - players["age"]
players["birth_year"] = players["born"]
players["multi_club"] = False

# Create fictional clubs
clubs = [
    "Northbridge FC",
    "Westfield United",
    "Eastwood City"
]

# Use existing league categories
leagues = [
    "ENG-Premier League",
    "ESP-La Liga",
    "ITA-Serie A"
]

# Assign clubs and leagues to the players
for index in players.index:
    players.loc[index, "team"] = clubs[index % 3]
    players.loc[index, "league"] = leagues[index % 3]

players["current_club_name"] = players["team"]

# Define the complete dataset structure
columns = [
    "player",
    "born",
    "age",
    "nation",
    "team",
    "league",
    "season",
    "pos",
    "playing_time_min",
    "fb_gls",
    "fb_ast",
    "np_xg_p90",
    "xa_p90",
    "shots_p90",
    "ss_successfulDribbles",
    "key_passes_p90",
    "ss_accurateCrosses",
    "ss_accuratePassesPercentage",
    "ss_tackles",
    "ss_interceptions",
    "ss_aerialDuelsWonPercentage",
    "ss_groundDuelsWonPercentage",
    "ss_topSpeed",
    "ss_minutesPlayed",
    "matching_key",
    "player_id",
    "name",
    "date_of_birth",
    "position",
    "sub_position",
    "foot",
    "height_in_cm",
    "current_club_name",
    "market_value_in_eur",
    "contract_expiration_date",
    "birth_year",
    "multi_club",
    "goals_p90",
    "assists_p90",
    "dribbles_p90",
    "crosses_p90",
    "tackles_p90",
    "interceptions_p90"
]

# Add missing columns
for column in columns:
    if column not in players.columns:
        players[column] = None

# Use the same column order as the main dataset
players = players[columns]


# Print the demo players
print(players)

# Test the attacking full-back profile
attacking_players = calculate_suitability_score(
    players, "Attacking full-back", "Left-Back"
)

ranked_players = rank_players(attacking_players)

print("\nAttacking full-backs:")
print(ranked_players[["player", "suitability_score"]])

# Test the defensive full-back profile
defensive_players = calculate_suitability_score(
    players, "Defensive full-back", "Left-Back"
)

ranked_players = rank_players(defensive_players)

print("\nDefensive full-backs:")
print(ranked_players[["player", "suitability_score"]])


# Test age and budget filtering
filtered_players = filter_players(
    players,
    budget=20000000,
    max_age=23
)

print("\nYoung and affordable players:")
print(filtered_players[["player", "age", "market_value_in_eur"]])

# Test position filtering
defenders = filter_players(players, position="Defender")

print("\nDefenders:")
print(defenders[["player", "position", "sub_position"]])

# Display the number of players in each position
print("\nPlayers by position:")
print(players["position"].value_counts())

# Test combined recruitment requirements
midfielders = filter_players(
    players,
    position="Midfield",
    max_age=25,
    budget=30000000
)

print("\nAffordable young midfielders:")
print(midfielders[["player", "age", "market_value_in_eur"]])


# Test the goalscorer profile
goalscorers = calculate_suitability_score(
    players, "Goalscorer", "Centre-Forward"
)

ranked_goalscorers = rank_players(goalscorers)

print("\nGoalscorers:")
print(ranked_goalscorers[
    ["player", "market_value_in_eur", "suitability_score"]
])

# Test goalscorers within a limited budget
affordable_goalscorers = filter_players(
    ranked_goalscorers,
    budget=20000000
)

print("\nGoalscorers within budget:")
print(affordable_goalscorers[
    ["player", "market_value_in_eur", "suitability_score"]
])

# Export the synthetic demo dataset
players.to_csv("demo/demo_players.csv", index=False)

print("\nDemo dataset successfully exported.")

