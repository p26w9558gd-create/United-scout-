from src.data_cleaning import create_matching_key


# Test a normal matching key
def test_matching_key():
    assert create_matching_key("Ben White", 1997) == "ben white_1997"


# Test names with accent marks
def test_accents():
    assert create_matching_key("Fábio Carvalho", 2002) == "fabio carvalho_2002"


# Test different birth years
def test_different_birth_years():
    assert create_matching_key("Pedro", 1987) != create_matching_key("Pedro", 2000)


# Test a missing player name
def test_missing_name():
    assert create_matching_key(None, 1997) is None


# Test a missing birth year
def test_missing_birth_year():
    assert create_matching_key("Ben White", None) is None


# Test birth year stored as a decimal number
def test_birth_year_format():
    assert create_matching_key("Ben White", 1997.0) == "ben white_1997"