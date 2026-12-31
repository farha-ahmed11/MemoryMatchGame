class ScoreManager:

    REWARDS = {
        "easy": 100,
        "medium": 200,
        "hard": 300
    }

    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.score = 0
        self.last_time = 0

    def add_match(self):
        self.score += self.REWARDS[self.difficulty]

    def add_mismatch(self):
        self.score = max(0, self.score - 10)

    def update_time(self, elapsed_time):
        current_time = int(elapsed_time)
        passed_seconds = current_time - self.last_time

        if self.score > 0 and passed_seconds > 0:
            self.score = max(0, self.score - passed_seconds)

        self.last_time = current_time

    def get_score(self):
        return self.score