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


