import pandas as pd

# List of the datasets
files = [
    "player_seasons.csv",
    "player_valuations.csv",
    "players.csv"
]

# Loading and inspecting the datasets

for file in files:
    print("\nDataset: ", file)

    data = pd.read_csv("data/raw/" + file)

    print("\nFirst five rows: ")
    print(data.head())

    print("\nNumber of rows and columns: ")
    print(data.shape)

    print("\nColumn names: ")
    for column in data.columns:
        print(column)

    print("-"*50)

