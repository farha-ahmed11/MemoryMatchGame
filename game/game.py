import random
import time

from game.card import Card
from game.player import Player

class MemoryGame:
    """Manages the core logic of the Memory Match game."""

    DIFFICULTY_LEVELS = {
        "easy": 6,
        "medium": 8,
        "hard": 12
    }

    def __init__(self, player, difficulty):
        if not isinstance(player, Player):
            raise TypeError("Player must be a Player object.")

        if not isinstance(difficulty, str):
            raise TypeError("Difficulty must be a string.")
        
        difficulty = difficulty.lower()
        
        if difficulty not in self.DIFFICULTY_LEVELS:
            raise ValueError("Invalid difficulty level.")

        self.player = player
        self.difficulty = difficulty
        self.total_pairs = self.DIFFICULTY_LEVELS[self.difficulty]

        
        self.attempts = 0
        self.matched_pairs = 0

        self.first_card = None
        self.second_card = None

        self.start_time = None
        self.end_time = None
        self.create_board()
    
    
    def create_board(self):
        """Creates and shuffles the cards for the game."""

        symbols = list("ABCDEFGHIJKL")[:self.total_pairs]

        card_values = symbols * 2

        self.cards = []

        for card_id, value in enumerate(card_values, start=1):
            card = Card(card_id, value)
            self.cards.append(card)

        random.shuffle(self.cards)
    def get_card(self, card_id):
        """Returns a card using its unique ID."""

        if not isinstance(card_id, int) or isinstance(card_id, bool):
            return None

        for card in self.cards:
            if card.card_id == card_id:
                return card

        return None

    def select_card(self, card_id):
        """Handles a player's card selection."""

        # Prevent selections after the game is completed
        if self.is_game_over():
            return False

        # Get the selected card
        card = self.get_card(card_id)

        if card is None:
            return False

        # Prevent selecting matched or revealed cards
        if card.is_matched or card.is_revealed:
            return False
        
        # Prevent selecting a third card
        if self.first_card is not None and self.second_card is not None:
            return False
        
        # Start timer on the first valid selection
        if self.start_time is None:
            self.start_time = time.monotonic()

        # Reveal the selected card
        card.reveal()

        # Store the first selected card
        if self.first_card is None:
            self.first_card = card

        # Store the second selected card
        elif self.second_card is None:
            self.second_card = card
            self.attempts += 1

        return True
    
    
    def check_match(self):
        """Checks whether the two selected cards match."""

        if self.first_card is None or self.second_card is None:
            return None

        if self.first_card.value == self.second_card.value:
            self.first_card.mark_matched()
            self.second_card.mark_matched()

            self.matched_pairs += 1
            self.finish_game()

            self.first_card = None
            self.second_card = None

            return "match"

        return "mismatch"
    
    
    def hide_unmatched_cards(self):
        """Hides the two cards if they do not match."""

        if self.first_card is None or self.second_card is None:
            return
        if self.first_card.value == self.second_card.value:
            return
        self.first_card.hide()
        self.second_card.hide()

        self.first_card = None
        self.second_card = None

    def get_elapsed_time(self):
        """Returns the elapsed game time in seconds."""

        if self.start_time is None:
            return 0

        if self.end_time is not None:
            return self.end_time - self.start_time

        return time.monotonic() - self.start_time
    
    
    def is_game_over(self):
        """Checks whether all pairs have been matched."""
        return self.matched_pairs == self.total_pairs
    
    
    def finish_game(self):
        """Records the game completion time."""

        if self.is_game_over() and self.end_time is None:
            self.end_time = time.monotonic()


    def restart(self):
        """Resets the game and creates a new shuffled board."""

        
        self.attempts = 0
        self.matched_pairs = 0

        self.first_card = None
        self.second_card = None

        self.start_time = None
        self.end_time = None

        self.create_board()

