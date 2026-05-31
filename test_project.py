import shutil
from unittest.mock import patch

from prettytable import PrettyTable

from .query_api import get_query
from .segmant_api import get_api, get_segmant

gamma_query = [
    [
        "I tolfte timmen : $b En gammal, dåraktig kvinnas bekännelser",
        "Almqvist, Gertrud",
        ["sv"],
        77571,
    ],
    [
        "Folkhumor : $b Skämtsagor och historier från olika länder för ung och gammal",
        "Grip, Elias",
        ["sv"],
        76487,
    ],
    [
        "La Fonction Gamma: Théorie, Histoire, Bibliographie",
        "Godefroy, Maurice",
        ["fr"],
        29800,
    ],
]  # Used to test get_query

correct_api = input("Enter API: ")  # Used to test get_segmant


def test_get_query():
    with patch("builtins.input", return_value="\\0"):
        assert get_query() is None
    with patch("builtins.input", return_value="gamma"):
        COLUMNS, _ = shutil.get_terminal_size()
        books_table = PrettyTable(("Title", "Author", "Language", "ID"))
        books_table.add_row(gamma_query[0], divider=True)
        books_table.add_row(gamma_query[1], divider=True)
        books_table.add_row(gamma_query[2], divider=True)
        if (test_query := get_query()) is not None:
            assert test_query.field_names == books_table.field_names
            assert test_query.rows == books_table.rows


def test_get_api():
    with patch(
        "builtins.input",
        return_value="abcd",
    ):
        assert get_api("write_only") == "abcd"
    assert get_api("read_first") == "abcd"


def test_get_segmant():
    mock_inputs = iter(["1", "6767", correct_api, "67", "1"])
    with patch("builtins.input", side_effect=lambda _: next(mock_inputs)):
        assert get_segmant() == ""

    mock_inputs = iter(["2", "6070", "70", "1"])
    with patch("builtins.input", side_effect=lambda _: next(mock_inputs)):
        assert (
            get_segmant()
            == "The author combines the power of writing a rattling good story with"
        )
