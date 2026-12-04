import unicodedata

# Standardizing the player names
def clean_name(name):
    #converting names to lower case
    name = name.lower()

    #removing spaces
    name = name.strip()

    #create empty string
    cleaned_name = ""

    #Remove accent marks
    for character in name:
        if not unicodedata.combining(character):
            cleaned_name = cleaned_name + character
    return cleaned_name