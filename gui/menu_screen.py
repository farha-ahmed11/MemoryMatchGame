import tkinter as tk
from tkinter import messagebox

from game.player import Player

class MenuScreen:

    def __init__(self, controller):
        self.controller = controller

    def show_main_menu(self):

        content = self.controller.create_screen()

        # Icon
        tk.Label(
            content,
            text="✦",
            font=("Arial", 38, "bold"),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["soft_blue"]
        ).pack(pady=(15, 0))

        # Title
        tk.Label(
            content,
            text="MEMORY MATCH",
            font=("Arial", 27, "bold"),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["navy"]
        ).pack(pady=(0, 8))

        # Subtitle
        tk.Label(
            content,
            text="Challenge your memory!",
            font=("Arial", 12),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["muted"]
        ).pack(pady=(0, 30))

        # New Game
        self.controller.create_button(
            content,
            "NEW GAME",
            self.show_game_setup,
            primary=True
        ).pack(pady=8)

        # Leaderboard
        self.controller.create_button(
            content,
            "LEADERBOARD",
            self.controller.leaderboard_screen.show_leaderboard
        ).pack(pady=8)

        # Exit
        self.controller.create_button(
            content,
            "EXIT GAME",
            self.controller.exit_game
        ).pack(pady=8)

        # Footer
        tk.Label(
            content,
            text="Find the pairs. Test your memory.",
            font=("Arial", 9, "italic"),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["muted"]
    ).pack(pady=(20, 0))

    def show_game_setup(self):

        content = self.controller.create_screen()

        # Title
        tk.Label(
            content,
            text="NEW GAME",
            font=("Arial", 25, "bold"),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["navy"]
        ).pack(pady=(8, 4))

        # Subtitle
        tk.Label(
            content,
            text="Let's get ready to play!",
            font=("Arial", 11),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["muted"]
        ).pack(pady=(0, 15))

        # Player name
        tk.Label(
            content,
            text="PLAYER NAME",
            font=("Arial", 10, "bold"),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["navy"]
        ).pack(anchor="w", padx=25, pady=(3, 6))

        self.player_name_var = tk.StringVar()

        name_entry = tk.Entry(
            content,
            textvariable=self.player_name_var,
            font=("Arial", 12),
            relief="solid",
            bd=1,
            fg=self.controller.COLORS["navy"]
        )

        name_entry.pack(
            fill="x",
            padx=25,
            ipady=6,
            pady=(0, 13)
        )

        # Difficulty title
        tk.Label(
            content,
            text="CHOOSE YOUR DIFFICULTY",
            font=("Arial", 10, "bold"),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["navy"]
        ).pack(anchor="w", padx=25, pady=(0, 8))

        # Difficulty variable
        self.difficulty_var = tk.StringVar(value="easy")

        # Difficulty options
        difficulties = [
            ("EASY", "6 Pairs", "easy"),
            ("MEDIUM", "8 Pairs", "medium"),
            ("HARD", "12 Pairs", "hard")
        ]

        self.difficulty_buttons = {}

        for title, description, value in difficulties:

            button = tk.Radiobutton(
                content,
                text=f"{title}   •   {description}",
                variable=self.difficulty_var,
                value=value,
                indicatoron=False,
                font=("Arial", 10, "bold"),
                width=27,
                height=1,
                relief="flat",
                bd=0,
                cursor="hand2",
                padx=8,
                pady=5,
                command=self.update_difficulty_buttons
            )

            button.pack(pady=3)

            self.difficulty_buttons[value] = button

        self.update_difficulty_buttons()

        # Start Game
        self.controller.create_button(
            content,
            "START GAME",
            self.confirm_game_setup,
            primary=True
        ).pack(pady=(13, 5))

        # Back
        self.controller.create_button(
            content,
            "BACK TO MENU",
            self.show_main_menu
        ).pack(pady=4)

        name_entry.focus_set()

    def update_difficulty_buttons(self):
        """Highlight the selected difficulty."""

        selected = self.difficulty_var.get()

        for value, button in self.difficulty_buttons.items():

            if value == selected:
                button.configure(
                    bg="#245B83",
                    fg=self.controller.COLORS["white"],
                    activebackground="#245B83",
                    activeforeground=self.controller.COLORS["white"],
                    selectcolor="#245B83"
                )

            else:
                button.configure(
                    bg=self.controller.COLORS["light_blue"],
                    fg=self.controller.COLORS["navy"],
                    activebackground=self.controller.COLORS["light_blue"],
                    activeforeground=self.controller.COLORS["navy"],
                    selectcolor=self.controller.COLORS["light_blue"]
                )

    def confirm_game_setup(self):
        """Validate and save player setup."""

        player_name = self.player_name_var.get().strip()
        difficulty = self.difficulty_var.get()

        try:
            player = Player(player_name)

        except (ValueError, TypeError) as error:
            messagebox.showerror(
                "Invalid Name",
                str(error)
            )
            return

        self.controller.start_game(player, difficulty)