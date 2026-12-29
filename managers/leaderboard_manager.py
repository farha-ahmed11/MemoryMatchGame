import json
from pathlib import Path


class LeaderboardManager:
    """Manages saving, loading, validating, and retrieving leaderboard results."""

    def __init__(self, file_path):
        """Initialize the manager with the leaderboard file path."""
        self.file_path = Path(file_path)

    def load_results(self):
        """Load leaderboard results from the JSON file.

        Returns an empty list if the file does not exist or is empty.
        Creates a backup if the file contains invalid JSON or is not a list.
        """
        if not self.file_path.exists():
            return []

        if self.file_path.stat().st_size == 0:
            return []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                results = json.load(file)

        except (json.JSONDecodeError, UnicodeDecodeError):
            results = None

        if not isinstance(results, list):
            backup_path = self.file_path.with_suffix(".bak")

            if backup_path.exists():
                counter = 1

                while True:
                    backup_path = self.file_path.with_name(
                        f"{self.file_path.stem}_{counter}.bak"
                    )

                    if not backup_path.exists():
                        break

                    counter += 1

            self.file_path.replace(backup_path)
            return []

        return results

    def save_results(self, results):
        """Save leaderboard results to the JSON file."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(results, file, indent=4)

    def add_result(self, result):
        """Add a new result to the leaderboard and save the updated results."""
        results = self.load_results()
        results.append(result)
        self.save_results(results)

    def is_valid_result(self, result):
        """Check whether a result dictionary contains valid leaderboard data."""
        required_fields = [
            "player_name",
            "difficulty",
            "score",
            "elapsed_time",
            "attempts"
        ]

        if not isinstance(result, dict):
            return False

        if not all(field in result for field in required_fields):
            return False
        if not isinstance(result["difficulty"], str):
            return False
        if result["difficulty"].lower() not in ["easy", "medium", "hard"]:
            return False

        if not isinstance(result["score"], int) or isinstance(result["score"], bool):
            return False

        if not isinstance(result["elapsed_time"], (int, float)) or isinstance(result["elapsed_time"], bool):
            return False

        if not isinstance(result["attempts"], int) or isinstance(result["attempts"], bool):
            return False

        if result["score"] < 0 or result["elapsed_time"] < 0 or result["attempts"] < 0:
            return False

        if not isinstance(result["player_name"], str) or not result["player_name"].strip():
            return False

        return True

    def get_results_by_difficulty(self, difficulty):
        """Return valid results matching the specified difficulty level."""
        if not isinstance(difficulty, str):
            raise TypeError("Difficulty must be a string.")

        difficulty = difficulty.lower()

        results = self.load_results()
        filtered_results = [
            result for result in results
            if self.is_valid_result(result)
            and result["difficulty"].lower() == difficulty
        ]

        return filtered_results

    def sort_results(self, results):
        """Sort results by score, elapsed time, and number of attempts."""
        return sorted(
            results,
            key=lambda result: (
                -result["score"],
                result["elapsed_time"],
                result["attempts"]
            )
        )

    def get_leaderboard(self, difficulty):
        """Return the sorted leaderboard for a specific difficulty level."""
        valid_difficulties = ["easy", "medium", "hard"]

        if not isinstance(difficulty, str):
            raise TypeError("Difficulty must be a string.")

        difficulty = difficulty.lower()

        if difficulty not in valid_difficulties:
            raise ValueError("Invalid difficulty level.")

        filtered_results = self.get_results_by_difficulty(difficulty)
        sorted_results = self.sort_results(filtered_results)

        return sorted_results
