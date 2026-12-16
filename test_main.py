from main import parse_choice


def test_parse_choice():
    assert parse_choice("2", 3) == 1
    assert parse_choice("0", 3) is None
    assert parse_choice("abc", 3) is None
    assert parse_choice("4", 3) is None