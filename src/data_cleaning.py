import unicodedata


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
