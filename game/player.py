class Player:

    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Player name must be a string.")

        value = value.strip()

        if not value:
            raise ValueError("Player name cannot be empty.")


        self._name = value

