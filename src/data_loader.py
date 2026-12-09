import pandas as pd

# Loading the processed player dataset
def load_players():
    players = pd.read_csv("data/processed/unitedscout_players.csv")
    return players
