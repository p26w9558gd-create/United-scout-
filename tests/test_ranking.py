from src.data_loader import load_players
from src.scouting import (
    tactical_weights,
    calculate_suitability_score,
    rank_players,
    filter_players
)


# Test all tactical profiles
def test_all_tactical_profiles():
    players = load_players()

    # Define a test position for each tactical profile
    test_positions = {
        "Attacking full-back": "Right-Back",
        "Defensive full-back": "Right-Back",
        "Defensive specialist": "Centre-Back",
        "Ball-playing defender": "Centre-Back",
        "Playmaker": "Central Midfield",
        "Box-to-box midfielder": "Central Midfield",
        "Ball-winning midfielder": "Defensive Midfield",
        "Deep-lying playmaker": "Defensive Midfield",
        "Goalscoring midfielder": "Attacking Midfield",
        "Wide midfielder": "Left Midfield",
        "Goalscorer": "Centre-Forward",
        "Creative forward": "Centre-Forward",
        "Fast winger": "Right Winger",
        "Creative winger": "Right Winger",
        "Goalscoring winger": "Right Winger"
    }

    assert len(tactical_weights) == 15
    assert set(tactical_weights) == set(test_positions)

    for profile in test_positions:
        weights = tactical_weights[profile]

        # Check that weights add up to 100 percent
        assert abs(sum(weights.values()) - 1) < 0.000001

        # Check that all required columns exist
        for statistic in weights:
            assert statistic in players.columns

        # Calculate suitability scores
        scored_players = calculate_suitability_score(
            players, profile, test_positions[profile]
        )

        # Check that the profile returns players
        assert not scored_players.empty, profile

        # Check that all scores are between 0 and 100
        assert scored_players["suitability_score"].between(
            0, 100.000001
        ).all(), profile

        # Check data quality requirements
        assert (scored_players["playing_time_min"] >= 900).all()
        assert (scored_players["multi_club"] == False).all()

        # Check that players have the correct position
        assert (
            scored_players["sub_position"] == test_positions[profile]
        ).all()

        # Rank players
        ranked_players = rank_players(scored_players)

        # Check that scores are sorted from highest to lowest
        assert ranked_players[
            "suitability_score"
        ].is_monotonic_decreasing

        # Check budget filtering
        filtered_players = filter_players(
            ranked_players, budget=20000000
        )

        assert (
            filtered_players["market_value_in_eur"] <= 20000000
        ).all()

        # Check that filtering does not change scores
        assert filtered_players["suitability_score"].equals(
            ranked_players.loc[
                filtered_players.index, "suitability_score"
            ]
        )

        print(
            profile + ": PASSED - "
            + str(len(ranked_players)) + " players"
        )