import pytest

from game.player import Player
from game.game import MemoryGame
from game.game_result import GameResult


def create_completed_game():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    pairs = {}

    for card in game.cards:
        pairs.setdefault(card.value, []).append(card)

    for pair in pairs.values():
        game.select_card(pair[0].card_id)
        game.select_card(pair[1].card_id)
        game.check_match()

    return game


def test_create_game_result_with_valid_data():
    game = create_completed_game()

    result = GameResult(game, 100)

    assert result.player_name == game.player.name
    assert result.difficulty == game.difficulty
    assert result.attempts == game.attempts
    assert result.elapsed_time == game.get_elapsed_time()
    assert result.matched_pairs == game.matched_pairs
    assert result.score == 100


def test_create_game_result_with_invalid_game():
    with pytest.raises(TypeError):
        GameResult("game", 100)


def test_create_game_result_for_unfinished_game():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    with pytest.raises(ValueError):
        GameResult(game, 100)


def test_score_must_be_integer():
    game = create_completed_game()

    with pytest.raises(TypeError):
        GameResult(game, 100.5)


def test_score_cannot_be_boolean():
    game = create_completed_game()

    with pytest.raises(TypeError):
        GameResult(game, True)


def test_score_cannot_be_negative():
    game = create_completed_game()

    with pytest.raises(ValueError):
        GameResult(game, -1)


def test_score_can_be_zero():
    game = create_completed_game()

    result = GameResult(game, 0)

    assert result.score == 0

def test_game_result_to_dict():
    game = create_completed_game()
    result = GameResult(game, 500)

    data = result.to_dict()

    assert data == {
        "player_name": game.player.name,
        "difficulty": game.difficulty,
        "attempts": game.attempts,
        "elapsed_time": game.get_elapsed_time(),
        "matched_pairs": game.matched_pairs,
        "score": 500
    }
