import pytest
from game.player import Player


def test_valid_player_name():
    player = Player("Ahmed")
    assert player.name == "Ahmed"


def test_player_name_with_numbers():
    player = Player("Player 1")
    assert player.name == "Player 1"


def test_empty_player_name():
    with pytest.raises(ValueError):
        Player("")


def test_player_name_with_spaces():
    with pytest.raises(ValueError):
        Player("   ")


def test_player_name_too_long():
    with pytest.raises(ValueError):
        Player("A" * 21)


def test_player_name_not_string():
    with pytest.raises(TypeError):
        Player(123)


def test_player_name_is_none():
    with pytest.raises(TypeError):
        Player(None)


def test_change_player_name():
    player = Player("Ahmed")
    player.name = "Omar"
    assert player.name == "Omar"


def test_change_player_name_to_invalid_value():
    player = Player("Ahmed")

    with pytest.raises(ValueError):
        player.name = ""