# UnitedScout – Demo Dataset

## Purpose

The demo dataset was created to demonstrate the main functionality of UnitedScout 
without relying on the original datasets.

It contains 14 synthetic players across four positions and three leagues. All player information, clubs and performance statistics are fictional.

## Files

- create_demo_data.py – Generates the synthetic dataset.
- demo_players.csv – Contains the synthetic player data.
- README.md – Describes the purpose and use of the demo.

## How to use the demo

The demo dataset can be used with the existing UnitedScout application instead of the original processed dataset.

Create a separate working directory with the same data folder structure as the main project. 
Copy demo_players.csv into its data/processed folder and rename the copy to unitedscout_players.csv. 
Start the existing Streamlit application from this working directory.

This allows the demo to run without modifying or overwriting the original dataset.

## Example scenarios

- Filter players by position, age and budget.
- Identify Oliver Smith as the highest-ranked attacking full-back.
- Identify Hugo Silva as the highest-ranked defensive full-back.
- Identify young and affordable midfielders.
- Identify Alex Wilson as the highest-ranked goalscorer within a budget of €20 million.
- Demonstrate the exclusion of Daniel Rossi from tactical ranking due to insufficient playing time.

## Verification and limitations

The demo dataset was tested using the existing filtering and ranking functions and successfully 
loaded into the Streamlit application.

The dataset is intended to demonstrate selected user stories and interesting test cases. It does not contain sufficient performance statistics for all 15 tactical profiles.