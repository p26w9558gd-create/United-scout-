import pandas as pd
from src.data_processing import prepare_dataset

# Test that the 25/26 season is the only one selected
def test_season_filtering():
    performance = pd.DataFrame({
        "player": ["Player A", "Player B", "Player C"],
        "season": [2425, 2526, 2526]
    })

    players = pd.DataFrame({
        "date_of_birth": [
            "2000-05-12",
            "2002-08-20",
            "2003-01-15",
        ]
    })

    latest_season, prepared_players = prepare_dataset(performance, players)

    assert len(latest_season) == 2
    assert latest_season["player"].tolist() == ["Player B", "Player C"]

# Test that birth years are extracted correctly
def test_birth_year_extraction():
    performance = pd.DataFrame({
        "season": [2526, 2526, 2526]
    })
    players = pd.DataFrame({
        "date_of_birth": [
            "2000-05-12",
            "2002-08-20",
            "2003-01-15",
        ]
    })

    latest_season, prepared_players = prepare_dataset(performance, players)

    assert "birth_year" in prepared_players.columns
    assert prepared_players["birth_year"].tolist()==[2000, 2002, 2003]

# Testing invalid birth date are handled correctly
def test_invalid_birth_date():

    performance = pd.DataFrame({
        "season": [2526, 2526]
    })

    players = pd.DataFrame({
        "date_of_birth": [
            "2000-05-12",
            "invalid_date"
        ]
    })

    latest_season, prepared_players = prepare_dataset(
        performance, players
    )

    assert prepared_players["birth_year"].iloc[0] == 2000

    assert pd.isna(prepared_players["birth_year"].iloc[1])

# Test that missing birth dates are handled correctly
def test_missing_birth_date():

    performance = pd.DataFrame({
        "season": [2526, 2526]
    })

    players = pd.DataFrame({
        "date_of_birth": [
            "2000-05-12",
            None
        ]
    })

    latest_season, prepared_players = prepare_dataset(
        performance, players
    )

    assert prepared_players["birth_year"].iloc[0] == 2000

    assert pd.isna(prepared_players["birth_year"].iloc[1])

