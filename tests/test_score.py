from game.player import Player
from game.game import MemoryGame
from managers.score_manager import ScoreManager


def test_initial_score_is_zero():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    score = ScoreManager.calculate_score(game)

    assert score == 0

def test_score_after_match():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.end_time = 101

    game.matched_pairs = 1
    game.attempts = 1

    score = ScoreManager.calculate_score(game)

    assert score == 99

def test_score_after_mismatch():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.end_time = 103

    game.attempts = 1
    game.matched_pairs = 0

    score = ScoreManager.calculate_score(game)

    assert score == 0

def test_score_with_matches_and_mismatches():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.end_time = 120

    game.attempts = 5
    game.matched_pairs = 3

    score = ScoreManager.calculate_score(game)

    assert score == 260

def test_score_by_difficulty():
    player = Player("Farha")

    expected_scores = {
        "easy": 100,
        "medium": 125,
        "hard": 150
    }

    for difficulty, expected_score in expected_scores.items():
        game = MemoryGame(player, difficulty)

        game.start_time = 100
        game.end_time = 100
        game.attempts = 1
        game.matched_pairs = 1

        score = ScoreManager.calculate_score(game)

        assert score == expected_score

def test_score_cannot_be_negative():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.end_time = 200

    game.attempts = 10
    game.matched_pairs = 1

    score = ScoreManager.calculate_score(game)

    assert score == 0



def test_score_for_medium_and_hard():
    player = Player("Farha")

    medium_game = MemoryGame(player, "medium")
    medium_game.start_time = 100
    medium_game.end_time = 110
    medium_game.attempts = 3
    medium_game.matched_pairs = 2

    hard_game = MemoryGame(player, "hard")
    hard_game.start_time = 100
    hard_game.end_time = 110
    hard_game.attempts = 3
    hard_game.matched_pairs = 2

    medium_score = ScoreManager.calculate_score(medium_game)
    hard_score = ScoreManager.calculate_score(hard_game)

    assert medium_score == 230
    assert hard_score == 280

def test_score_truncates_elapsed_time():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.end_time = 102.9

    game.attempts = 1
    game.matched_pairs = 1

    score = ScoreManager.calculate_score(game)

    assert score == 98

def test_score_resets_after_restart():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.end_time = 110
    game.attempts = 2
    game.matched_pairs = 2

    game.restart()

    score = ScoreManager.calculate_score(game)

    assert score == 0

def test_score_is_integer():
    player = Player("Farha")
    game = MemoryGame(player, "easy")

    game.start_time = 100
    game.end_time = 101.5

    game.attempts = 1
    game.matched_pairs = 1

    score = ScoreManager.calculate_score(game)

    assert isinstance(score, int)
