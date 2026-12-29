import pytest
from game.game import MemoryGame
from game.player import Player
from collections import Counter
from unittest.mock import patch


def test_create_game_with_valid_data():
    player = Player("Farha")

    game = MemoryGame(player, "easy")

    assert game.player == player
    assert game.difficulty == "easy"
    assert game.total_pairs == 6
    assert game.attempts == 0
    assert game.matched_pairs == 0
    assert game.start_time is None
    assert game.end_time is None

def test_create_game_with_invalid_player():
    with pytest.raises(TypeError):
        MemoryGame("Farha", "easy")

def test_create_game_with_non_string_difficulty():
    player = Player("Farha")

    with pytest.raises(TypeError):
        MemoryGame(player, 123)

def test_create_game_with_invalid_difficulty():
    player = Player("Farha")

    with pytest.raises(ValueError):
        MemoryGame(player, "expert")

@pytest.mark.parametrize(
    "difficulty, expected_cards",
    [
        ("easy", 12),
        ("medium", 16),
        ("hard", 24)
    ]
)

def test_board_has_correct_number_of_cards(difficulty, expected_cards):
    player = Player("Farha")
    game = MemoryGame(player, difficulty)

    assert len(game.cards) == expected_cards

def test_each_symbol_appears_exactly_twice():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    symbol_counts = Counter(card.value for card in game.cards)

    assert all(count == 2 for count in symbol_counts.values())

def test_all_cards_have_unique_ids():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    card_ids = [card.card_id for card in game.cards]

    assert len(card_ids) == len(set(card_ids))

def test_create_board_calls_shuffle():
    player = Player("Farha")

    with patch("game.game.random.shuffle") as mock_shuffle:
        MemoryGame(player, "easy")

        mock_shuffle.assert_called_once()

def test_get_card_returns_correct_card():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    card = game.get_card(3)

    assert card is not None
    assert card.card_id == 3

def test_get_card_returns_none_for_invalid_id():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    card = game.get_card(100)

    assert card is None


def test_select_first_card():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    result = game.select_card(1)

    assert result is True
    assert game.first_card.card_id == 1
    assert game.first_card.is_revealed is True
    assert game.second_card is None
    assert game.attempts == 0
    assert game.start_time is not None

def test_select_second_card():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.select_card(1)
    result = game.select_card(2)

    assert result is True
    assert game.first_card.card_id == 1
    assert game.second_card.card_id == 2
    assert game.second_card.is_revealed is True
    assert game.attempts == 1

def test_select_invalid_card_id():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    result = game.select_card(100)

    assert result is False
    assert game.first_card is None
    assert game.attempts == 0
    assert game.start_time is None

def test_cannot_select_same_card_twice():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.select_card(1)
    result = game.select_card(1)

    assert result is False
    assert game.first_card.card_id == 1
    assert game.second_card is None
    assert game.attempts == 0

def test_cannot_select_already_revealed_card():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.select_card(1)
    game.select_card(2)

    result = game.select_card(1)

    assert result is False
    assert game.attempts == 1

def test_cannot_select_third_card_before_hiding_mismatch():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.select_card(1)
    game.select_card(2)

    result = game.select_card(3)

    assert result is False
    assert game.second_card.card_id == 2
    assert game.get_card(3).is_revealed is False
    assert game.attempts == 1

def test_check_match_returns_match():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    first_card = game.cards[0]
    second_card = next(
        card for card in game.cards
        if card.value == first_card.value and card.card_id != first_card.card_id
    )

    game.select_card(first_card.card_id)
    game.select_card(second_card.card_id)

    result = game.check_match()

    assert result == "match"
    assert first_card.is_matched is True
    assert second_card.is_matched is True
    assert first_card.is_revealed is True
    assert second_card.is_revealed is True
    assert game.matched_pairs == 1
    assert game.first_card is None
    assert game.second_card is None

def test_check_match_returns_mismatch():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    first_card = game.cards[0]
    second_card = next(
        card for card in game.cards
        if card.value != first_card.value
    )

    game.select_card(first_card.card_id)
    game.select_card(second_card.card_id)

    result = game.check_match()

    assert result == "mismatch"
    assert first_card.is_matched is False
    assert second_card.is_matched is False
    assert first_card.is_revealed is True
    assert second_card.is_revealed is True
    assert game.matched_pairs == 0
    assert game.first_card is first_card
    assert game.second_card is second_card
    assert game.attempts == 1

def test_hide_unmatched_cards():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    first_card = game.cards[0]
    second_card = next(
        card for card in game.cards
        if card.value != first_card.value
    )

    game.select_card(first_card.card_id)
    game.select_card(second_card.card_id)

    game.check_match()
    game.hide_unmatched_cards()

    assert first_card.is_revealed is False
    assert second_card.is_revealed is False

    assert game.first_card is None
    assert game.second_card is None

def test_check_match_without_two_selected_cards():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    result = game.check_match()

    assert result is None
    assert game.matched_pairs == 0
    assert game.attempts == 0

def test_elapsed_time_before_game_starts():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    assert game.start_time is None
    assert game.get_elapsed_time() == 0

def test_timer_starts_on_first_valid_card_selection():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    assert game.start_time is None

    first_card = game.cards[0]
    result = game.select_card(first_card.card_id)

    assert result is True
    assert game.start_time is not None


def test_finish_game_records_end_time():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.matched_pairs = game.total_pairs

    with patch("game.game.time.monotonic", return_value=150):
        game.finish_game()

    assert game.end_time == 150
    assert game.get_elapsed_time() == 50

def test_elapsed_time_does_not_change_after_game_ends():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.matched_pairs = game.total_pairs

    with patch("game.game.time.monotonic", return_value=150):
        game.finish_game()

    with patch("game.game.time.monotonic", return_value=200):
        elapsed = game.get_elapsed_time()

    assert elapsed == 50

def test_game_is_not_over_initially():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    assert game.is_game_over() is False

def test_game_is_over_when_all_pairs_are_matched():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    pairs = {}

    for card in game.cards:
        pairs.setdefault(card.value, []).append(card)

    for pair in pairs.values():
        game.select_card(pair[0].card_id)
        game.select_card(pair[1].card_id)

        result = game.check_match()

        assert result == "match"

    assert game.matched_pairs == game.total_pairs
    assert game.is_game_over() is True

def test_cannot_select_card_after_game_is_over():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    pairs = {}

    for card in game.cards:
        pairs.setdefault(card.value, []).append(card)

    for pair in pairs.values():
        game.select_card(pair[0].card_id)
        game.select_card(pair[1].card_id)
        game.check_match()

    card = game.cards[0]

    result = game.select_card(card.card_id)

    assert result is False
    assert game.attempts == game.total_pairs

def test_restart_resets_game_state():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    # Start the game
    game.select_card(game.cards[0].card_id)

    # Restart the game
    game.restart()

    assert game.attempts == 0
    assert game.matched_pairs == 0

    assert game.first_card is None
    assert game.second_card is None

    assert game.start_time is None
    assert game.end_time is None

    for card in game.cards:
        assert card.is_revealed is False
        assert card.is_matched is False

    assert len(game.cards) == 12

def test_get_card_returns_none_for_boolean_id():
        player = Player("Farha")
        game = MemoryGame(player, "easy")

        assert game.get_card(True) is None


def test_get_card_returns_none_for_float_id():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    assert game.get_card(1.0) is None

def test_cannot_select_card_when_game_is_over():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    with patch.object(game, "is_game_over", return_value=True):
        result = game.select_card(1)

    assert result is False
    assert game.get_card(1).is_revealed is False
    assert game.attempts == 0

def test_restart_creates_new_card_objects():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    old_cards = game.cards.copy()

    game.restart()

    for old_card, new_card in zip(old_cards, game.cards):
        assert old_card is not new_card
