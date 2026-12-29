from managers.leaderboard_manager import LeaderboardManager
import pytest

def test_load_results_when_file_does_not_exist(tmp_path):
    file_path = tmp_path / "leaderboard.json"

    manager = LeaderboardManager(file_path)

    assert manager.load_results() == []

def test_load_results_when_file_is_empty(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    file_path.write_text("", encoding="utf-8")

    manager = LeaderboardManager(file_path)

    assert manager.load_results() == []

def test_load_results_with_valid_data(tmp_path):
    file_path = tmp_path / "leaderboard.json"

    expected_data = [
        {
            "player_name": "Farha",
            "difficulty": "easy",
            "score": 500
        }
    ]

    import json
    file_path.write_text(json.dumps(expected_data), encoding="utf-8")

    manager = LeaderboardManager(file_path)

    assert manager.load_results() == expected_data




def test_save_results(tmp_path):
    file_path = tmp_path / "leaderboard.json"

    manager = LeaderboardManager(file_path)

    results = [
        {
            "player_name": "Farha",
            "difficulty": "easy",
            "score": 500
        }
    ]

    manager.save_results(results)

    assert file_path.exists()

    saved_data = manager.load_results()

    assert saved_data == results

def test_save_multiple_results(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    manager = LeaderboardManager(file_path)

    results = [
        {"player_name": "Farha", "difficulty": "easy", "score": 500},
        {"player_name": "Ahmed", "difficulty": "hard", "score": 800}
    ]

    manager.save_results(results)

    saved_data = manager.load_results()

    assert saved_data == results
    assert len(saved_data) == 2

def test_add_result_preserves_old_results(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    manager = LeaderboardManager(file_path)

    old_results = [
        {"player_name": "Ahmed", "difficulty": "easy", "score": 300}
    ]

    manager.save_results(old_results)

    new_result = {
        "player_name": "Farha",
        "difficulty": "hard",
        "score": 800
    }

    manager.add_result(new_result)

    assert manager.load_results() == old_results + [new_result]

def test_get_results_by_difficulty(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    manager = LeaderboardManager(file_path)
    results = [
    {
        "player_name": "Ahmed",
        "difficulty": "easy",
        "score": 300,
        "elapsed_time": 60,
        "attempts": 10
    },
    {
        "player_name": "Farha",
        "difficulty": "hard",
        "score": 800,
        "elapsed_time": 40,
        "attempts": 8
    },
    {
        "player_name": "Mona",
        "difficulty": "easy",
        "score": 450,
        "elapsed_time": 50,
        "attempts": 9
    }
    ]

    manager.save_results(results)

    easy_results = manager.get_results_by_difficulty("easy")

    assert easy_results == [
    {
        "player_name": "Ahmed",
        "difficulty": "easy",
        "score": 300,
        "elapsed_time": 60,
        "attempts": 10
    },
    {
        "player_name": "Mona",
        "difficulty": "easy",
        "score": 450,
        "elapsed_time": 50,
        "attempts": 9
    }
    ]

def test_sort_results(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    manager = LeaderboardManager(file_path)

    results = [
        {
            "player_name": "Ahmed",
            "difficulty": "easy",
            "score": 300,
            "elapsed_time": 60,
            "attempts": 10
        },
        {
            "player_name": "Farha",
            "difficulty": "easy",
            "score": 500,
            "elapsed_time": 80,
            "attempts": 12
        },
        {
            "player_name": "Mona",
            "difficulty": "easy",
            "score": 500,
            "elapsed_time": 50,
            "attempts": 8
        },
        {
            "player_name": "Ali",
            "difficulty": "easy",
            "score": 500,
            "elapsed_time": 50,
            "attempts": 6
        }
    ]

    sorted_results = manager.sort_results(results)

    assert [result["player_name"] for result in sorted_results] == [
        "Ali",
        "Mona",
        "Farha",
        "Ahmed"
    ]

def test_get_leaderboard(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    manager = LeaderboardManager(file_path)

    results = [
        {
            "player_name": "Ahmed",
            "difficulty": "easy",
            "score": 300,
            "elapsed_time": 60,
            "attempts": 10
        },
        {
            "player_name": "Farha",
            "difficulty": "hard",
            "score": 800,
            "elapsed_time": 40,
            "attempts": 8
        },
        {
            "player_name": "Mona",
            "difficulty": "easy",
            "score": 500,
            "elapsed_time": 50,
            "attempts": 8
        }
    ]

    manager.save_results(results)

    leaderboard = manager.get_leaderboard("easy")

    assert [result["player_name"] for result in leaderboard] == [
        "Mona",
        "Ahmed"
    ]

def test_get_leaderboard_with_invalid_difficulty(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    manager = LeaderboardManager(file_path)

    with pytest.raises(ValueError):
        manager.get_leaderboard("expert")

def test_get_leaderboard_ignores_incomplete_results(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    manager = LeaderboardManager(file_path)

    results = [
        {
            "player_name": "Ahmed",
            "difficulty": "easy",
            "score": 300,
            "elapsed_time": 60,
            "attempts": 10
        },
        {
            "player_name": "Mona",
            "difficulty": "easy",
            "score": 500
        }
    ]

    manager.save_results(results)

    leaderboard = manager.get_leaderboard("easy")

    assert [result["player_name"] for result in leaderboard] == ["Ahmed"]

def test_load_results_creates_backup_for_corrupted_file(tmp_path):
    file_path = tmp_path / "leaderboard.json"

    file_path.write_text("{invalid json", encoding="utf-8")

    manager = LeaderboardManager(file_path)

    results = manager.load_results()

    backup_path = file_path.with_suffix(".bak")

    assert results == []
    assert backup_path.exists()
    assert backup_path.read_text(encoding="utf-8") == "{invalid json"
    
def test_load_results_does_not_overwrite_existing_backup(tmp_path):
        file_path = tmp_path / "leaderboard.json"
        backup_path = tmp_path / "leaderboard.bak"

        file_path.write_text("{invalid json", encoding="utf-8")
        backup_path.write_text("old backup", encoding="utf-8")

        manager = LeaderboardManager(file_path)

        results = manager.load_results()

        new_backup_path = tmp_path / "leaderboard_1.bak"

        assert results == []
        assert backup_path.read_text(encoding="utf-8") == "old backup"
        assert new_backup_path.exists()
        assert new_backup_path.read_text(encoding="utf-8") == "{invalid json"
        
        
def test_load_results_creates_backup_when_json_is_not_a_list(tmp_path):
    file_path = tmp_path / "leaderboard.json"
    file_path.write_text('{"player": "Ahmed"}', encoding="utf-8")

    manager = LeaderboardManager(file_path)

    results = manager.load_results()

    backup_path = file_path.with_suffix(".bak")

    assert results == []
    assert backup_path.exists()
    assert backup_path.read_text(encoding="utf-8") == '{"player": "Ahmed"}'
    
def test_save_results_creates_directory_if_not_exists(tmp_path):
    file_path = tmp_path / "new_folder" / "leaderboard.json"

    manager = LeaderboardManager(file_path)

    results = [
        {
            "player_name": "Ahmed",
            "difficulty": "easy",
            "score": 100,
            "elapsed_time": 30,
            "attempts": 6
        }
    ]

    manager.save_results(results)

    assert file_path.exists()
    assert manager.load_results() == results