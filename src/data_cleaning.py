import unicodedata
import pandas as pd


# Standardize player names
def clean_name(name):

    # Convert to lowercase
    name = name.lower()

    # Remove unnecessary spaces
    name = name.strip()

    # Separate letters and accents
    name = unicodedata.normalize("NFD", name)

    # Create an empty string
    cleaned_name = ""

    # Remove accent marks
    for character in name:

        if not unicodedata.combining(character):
            cleaned_name = cleaned_name + character

    return cleaned_name


# Create a matching key using name and birth year
def create_matching_key(name, birth_year):

    # Check for missing information
    if pd.isna(name) or pd.isna(birth_year):
        return None

    # Standardize the player name
    cleaned_name = clean_name(name)

    # Convert birth year to an integer
    birth_year = int(birth_year)

    # Combine name and birth year
    matching_key = cleaned_name + "_" + str(birth_year)

    return matching_key


# Calculating performance stats in order to get them to per 90 minutes (per match)
def calculate_per_90(statistic, minutes):
    # Checking for missing values
    if pd.isna(statistic) or pd.isna(minutes):
        return None

    # checking for invalid playing time
    if minutes <= 0:
        return None

    # Calculate the statistic per 90 minutes
    per_90 = (statistic / minutes) * 90
    return per_90
