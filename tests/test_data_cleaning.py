from src.data_cleaning import clean_name


# Test lowercase conversion
def test_lowercase():
    assert clean_name("BEN WHITE") == "ben white"


# Test removal of unnecessary spaces
def test_spaces():
    assert clean_name("  Ben White  ") == "ben white"


# Test removal of accent marks
def test_accents():
    assert clean_name("Fábio Carvalho") == "fabio carvalho"


# Test another player name with accent marks
def test_buendia():
    assert clean_name("Emi Buendía") == "emi buendia"


# Test matching of different name formats
def test_name_matching():
    assert clean_name("Fábio Carvalho") == clean_name("Fabio Carvalho")