# Filter players based on recruitment preferences
def filter_players(
        players,
        budget = None,
        position = None,
        sub_position = None,
        min_age = None,
        max_age = None,
        leagues = None
):
    filtered_players = players.copy()

    # Filter by max budget
    if budget is not None:
        filtered_players = filtered_players[
            filtered_players["market_value_in_eur"] <= budget
            ]
    # Filter by position
    if position and position != "All positions":
        filtered_players = filtered_players[filtered_players["position"] == position]

    # Filter by sub position
    if sub_position and sub_position != "All sub-positions":
        filtered_players = filtered_players[filtered_players["sub_position"] == sub_position]

    # Filter by minimum age
    if min_age is not None:
        filtered_players = filtered_players[filtered_players["age"] >= min_age]

    # Filter by Maximum Age
    if max_age is not None:
        filtered_players = filtered_players[filtered_players["age"] <= max_age]

    # Filter by leagues
    if leagues:
        filtered_players = filtered_players[filtered_players["league"].isin(leagues)]

    return filtered_players

# Define stats and weight for tactical profiles
tactical_weights = {
    "Attacking full-back": {
        "crosses_p90": 0.30,
        "dribbles_p90": 0.30,
        "xa_p90": 0.25,
        "ss_accuratePassesPercentage": 0.15
    },
    "Defensive full-back":{
        "tackles_p90": 0.35,
        "interceptions_p90": 0.30,
        "ss_groundDuelsWonPercentage": 0.25,
        "ss_aerialDuelsWonPercentage": 0.10
    },
    "Defensive specialist":{
        "ss_aerialDuelsWonPercentage": 0.35,
        "ss_groundDuelsWonPercentage": 0.20,
        "interceptions_p90": 0.25,
        "tackles_p90": 0.20
    },
    "Ball-playing defender":{
        "ss_accuratePassesPercentage": 0.40,
        "key_passes_p90": 0.20,
        "interceptions_p90": 0.20,
        "ss_aerialDuelsWonPercentage": 0.20,
    },
    "Playmaker":{
        "key_passes_p90": 0.35,
        "xa_p90": 0.30,
        "ss_accuratePassesPercentage": 0.25,
        "dribbles_p90":0.10
    },
    "Box-to-box midfielder":{
        "tackles_p90": 0.25,
        "interceptions_p90": 0.25,
        "dribbles_p90": 0.20,
        "xa_p90": 0.15,
        "goals_p90": 0.15
    },
    "Ball-winning midfielder": {
        "tackles_p90": 0.40,
        "interceptions_p90": 0.30,
        "ss_groundDuelsWonPercentage": 0.30
    },
    "Deep-lying playmaker": {
        "ss_accuratePassesPercentage": 0.40,
        "key_passes_p90": 0.25,
        "xa_p90": 0.20,
        "interceptions_p90": 0.15
    },
    "Goalscoring midfielder": {
        "goals_p90": 0.35,
        "np_xg_p90": 0.30,
        "shots_p90": 0.20,
        "xa_p90": 0.15
    },
    "Wide midfielder": {
        "crosses_p90": 0.30,
        "dribbles_p90": 0.25,
        "xa_p90": 0.20,
        "key_passes_p90": 0.15,
        "tackles_p90": 0.10
    },
    "Goalscorer":{
        "goals_p90": 0.40,
        "np_xg_p90": 0.35,
        "shots_p90": 0.15,
        "ss_aerialDuelsWonPercentage": 0.10
    },
    "Creative forward": {
        "xa_p90": 0.30,
        "key_passes_p90": 0.30,
        "assists_p90": 0.25,
        "dribbles_p90": 0.15
    },
    "Fast winger":{
        "ss_topSpeed": 0.50,
        "dribbles_p90": 0.30,
        "crosses_p90": 0.10,
        "xa_p90": 0.10
    },
    "Creative winger": {
        "xa_p90": 0.30,
        "key_passes_p90": 0.25,
        "crosses_p90": 0.25,
        "dribbles_p90": 0.20
    },
    "Goalscoring winger": {
        "goals_p90": 0.35,
        "np_xg_p90": 0.30,
        "shots_p90": 0.20,
        "dribbles_p90": 0.15
    }

}

# Normalizing the stats to a number between 0 and 1
def normalize_statistic(values):
    min_value = values.min()
    max_value = values.max()

    # Avoiding division by zero
    if max_value == min_value:
        return values * 0

    normalized_value = (values - min_value) / (max_value - min_value)
    return normalized_value

# Prep players for tactical ranking
def prepare_ranking_data (players, profile):
    ranking_players = players.copy()

    # Require a min of 900 mins played
    ranking_players = ranking_players[ranking_players["playing_time_min"]>=900]

    # Excluding players with multi club stats
    ranking_players = ranking_players[ranking_players["multi_club"]==False]

    # get stats for tactical profile
    weights = tactical_weights[profile]

    # Exclude players with missing stats
    for statistic in weights:
        ranking_players = ranking_players[ranking_players[statistic].notna()]

    return ranking_players


# Calculate suitability scores for a tactical profile
def calculate_suitability_score(players, profile, sub_position):

    # Select comparable players
    ranking_players = players[
        players["sub_position"] == sub_position
    ].copy()

    # Prepare players for ranking
    ranking_players = prepare_ranking_data(
        ranking_players, profile
    )

    # Get statistics and weights
    weights = tactical_weights[profile]

    # Initialize suitability scores
    ranking_players["suitability_score"] = 0.0

    # Calculate weighted scores
    for statistic in weights:
        normalized_values = normalize_statistic(
            ranking_players[statistic]
        )
        weight = weights[statistic]
        ranking_players["suitability_score"] += (
            normalized_values * weight
        )

    # Convert scores to a scale between 0 and 100
    ranking_players["suitability_score"] = (
        ranking_players["suitability_score"] * 100
    )

    return ranking_players


# Rank players by suitability score
def rank_players(players):
    ranked_players = players.sort_values(
        by="suitability_score",
        ascending=False
    )
    return ranked_players

