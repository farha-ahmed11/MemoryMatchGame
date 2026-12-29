class Card:
    """Represents a single card in the memory matching game."""

    def __init__(self, card_id, value):
        self.card_id = card_id
        self.value = value
        self.is_revealed = False
        self.is_matched = False

    @property
    def card_id(self):
        return self._card_id

    @card_id.setter
    def card_id(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Card ID must be an integer.")

        if value <= 0:
            raise ValueError("Card ID must be positive.")

        self._card_id = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, value):
        if not isinstance(value, str):
            raise TypeError("Card value must be a string.")

        value = value.strip()

        if not value:
            raise ValueError("Card value cannot be empty.")

        self._value = value

    def reveal(self):
        """Reveals the card if it is not already matched."""
        if not self.is_matched:
            self.is_revealed = True

    def hide(self):
        """Hides the card if it is not already matched."""
        if not self.is_matched:
            self.is_revealed = False

    def mark_matched(self):
        """Marks the card as matched and keeps it revealed."""
        self.is_matched = True
        self.is_revealed = True
