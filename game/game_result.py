from game.game import MemoryGame
class GameResult:
    """Stores the final result of a completed game."""

    def __init__(self, game, score):
        if not isinstance(game, MemoryGame):
            raise TypeError("Game must be a MemoryGame object.")
        if not game.is_game_over():
            raise ValueError("Cannot create a result for an unfinished game.")
        if not isinstance(score, int) or isinstance(score, bool):
            raise TypeError("Score must be an integer.")

        if score < 0:
            raise ValueError("Score cannot be negative.")
        self.player_name = game.player.name
        self.difficulty = game.difficulty
        self.attempts = game.attempts
        self.elapsed_time = game.get_elapsed_time()
        self.matched_pairs = game.matched_pairs
        self.score = score

    def to_dict(self):
        return {
            "player_name": self.player_name,
            "difficulty": self.difficulty,
            "attempts": self.attempts,
            "elapsed_time": self.elapsed_time,
            "matched_pairs": self.matched_pairs,
            "score": self.score
        }
