
from managers.score_manager import ScoreManager


def test_initial_score_is_zero():
    manager = ScoreManager("easy")

    assert manager.get_score() == 0


def test_score_after_match():
    manager = ScoreManager("easy")

    manager.add_match()

    assert manager.get_score() == 100


def test_score_after_mismatch():
    manager = ScoreManager("easy")

    manager.add_match()
    manager.add_mismatch()

    assert manager.get_score() == 90


def test_score_with_matches_and_mismatches():
    manager = ScoreManager("easy")

    manager.add_match()
    manager.add_match()
    manager.add_match()

    manager.add_mismatch()
    manager.add_mismatch()

    assert manager.get_score() == 280


def test_score_by_difficulty():
    expected_scores = {
        "easy": 100,
        "medium": 200,
        "hard": 300
    }

    for difficulty, expected_score in expected_scores.items():
        manager = ScoreManager(difficulty)

        manager.add_match()

        assert manager.get_score() == expected_score


def test_score_cannot_be_negative():
    manager = ScoreManager("easy")

    manager.add_mismatch()

    assert manager.get_score() == 0


def test_score_truncates_elapsed_time():
    manager = ScoreManager("easy")

    manager.add_match()
    manager.update_time(2.9)

    assert manager.get_score() == 98


def test_score_does_not_apply_old_penalties_to_new_match():
    manager = ScoreManager("easy")

    manager.update_time(7)
    manager.add_mismatch()

    manager.add_match()

    assert manager.get_score() == 100


def test_time_deduction_after_new_match():
    manager = ScoreManager("easy")

    manager.update_time(7)
    manager.add_mismatch()
    manager.add_match()

    manager.update_time(8)

    assert manager.get_score() == 99
