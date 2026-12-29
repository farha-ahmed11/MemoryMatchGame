class ScoreManager:
    """Calculates the player's score based on game performance."""

    REWARDS = {
        "easy": 100,
        "medium": 125,
        "hard": 150
    }

    @staticmethod
    def calculate_score(game):
        """Calculates the current score of a game."""

        matches = game.matched_pairs
        mismatches = game.attempts - matches
        elapsed_time = int(game.get_elapsed_time())

        reward = ScoreManager.REWARDS[game.difficulty]

        score = (reward * matches) - (10 * mismatches) - elapsed_time

        return max(0, score)
