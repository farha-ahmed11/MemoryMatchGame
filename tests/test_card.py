import pytest
from game.card import Card



def test_valid_card_id():
    card = Card(1, "A")
    assert card.card_id == 1


def test_card_id_not_integer():
    with pytest.raises(TypeError):
        Card("1", "A")


def test_card_id_is_boolean():
    with pytest.raises(TypeError):
        Card(True, "A")


def test_card_id_is_zero_or_negative():
    with pytest.raises(ValueError):
        Card(0, "A")

    with pytest.raises(ValueError):
        Card(-1, "A")



def test_valid_card_value():
    card = Card(1, "A")
    assert card.value == "A"


def test_card_value_not_string():
    with pytest.raises(TypeError):
        Card(1, 100)


def test_card_value_is_empty():
    with pytest.raises(ValueError):
        Card(1, "")

    with pytest.raises(ValueError):
        Card(1, "   ")

def test_card_value_removes_whitespace():
    card = Card(1, " A ")
    assert card.value == "A"
    
def test_reveal_card():
    card = Card(1, "A")
    card.reveal()

    assert card.is_revealed is True


def test_hide_card():
    card = Card(1, "A")
    card.reveal()
    card.hide()

    assert card.is_revealed is False



def test_hide_matched_card():
    card = Card(1, "A")
    card.mark_matched()
    card.hide()

    assert card.is_matched is True
    assert card.is_revealed is True


def test_mark_card_as_matched():
    card = Card(1, "A")
    card.mark_matched()

    assert card.is_matched is True
    assert card.is_revealed is True


def test_new_card_initial_state():
    card = Card(1, "A")

    assert card.is_revealed is False
    assert card.is_matched is False
