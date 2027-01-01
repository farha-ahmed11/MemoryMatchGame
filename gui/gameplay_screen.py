
import tkinter as tk
from managers.score_manager import ScoreManager
from game.game_result import GameResult

class GameplayScreen:

    def __init__(self, controller):
        self.controller = controller
        self.timer_job = None
        self.mismatch_job = None
        self.screen_active = False

    
   
    def show_gameplay(self):
       

        self.stop_timer()
        self.screen_active = True

        content = self.controller.create_gameplay_screen()
        self.score_manager = ScoreManager(self.controller.difficulty)

        bg = self.controller.COLORS["background"]

        # Player name
        tk.Label(
            content,
            text=f"Player: {self.controller.player.name}",
            font=("Arial", 16, "bold"),
            bg=bg,
            fg=self.controller.COLORS["white"],
            wraplength=600,
            justify="center"
        ).pack(
            pady=(10, 3),
            padx=20
        )

        # Difficulty
        tk.Label(
            content,
            text=f"Difficulty: {self.controller.difficulty.capitalize()}",
            font=("Arial", 12),
            bg=bg,
            fg=self.controller.COLORS["sky_blue"]
        ).pack(pady=(0, 5))

        # Game statistics
        self.stats_label = tk.Label(
            content,
            text=(
                f"Time: 0s   |   Attempts: 0   |   "
                f"Matched: 0/{self.controller.game.total_pairs}"
            ),
            font=("Arial", 12, "bold"),
            bg=bg,
            fg=self.controller.COLORS["sky_blue"]
        )
        self.stats_label.pack(pady=(0, 8))
        # Score
        self.score_label = tk.Label(
            content,
            text="Score: 0",
            font=("Arial", 16, "bold"),
            bg=bg,
            fg=self.controller.COLORS["sky_blue"]
        )

        self.score_label.pack(pady=(0, 8))
        # Cards area
        self.cards_frame = tk.Frame(
            content,
            bg=bg
        )

        self.cards_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=5
        )

        self.card_buttons = {}

        columns = 4
        total_cards = len(self.controller.game.cards)
        rows = (total_cards + columns - 1) // columns

        # Make all columns equal in size
        for column in range(columns):
            self.cards_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="cards"
            )

        # Make all rows equal in size
        for row in range(rows):
            self.cards_frame.grid_rowconfigure(
                row,
                weight=1,
                uniform="cards"
            )

        # Create cards
        for index, card in enumerate(self.controller.game.cards):

            row = index // columns
            column = index % columns

            button = tk.Button(
                self.cards_frame,
                text="?",
                font=("Arial", 22, "bold"),
                bg=self.controller.COLORS["light_blue"],
                fg=self.controller.COLORS["navy"],
                activebackground=self.controller.COLORS["sky_blue"],
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda card_id=card.card_id: self.on_card_click(card_id)
            )

            button.grid(
                row=row,
                column=column,
                padx=6,
                pady=6,
                sticky="nsew"
            )

            self.card_buttons[card.card_id] = button

        # Buttons area
        bottom_frame = tk.Frame(
            content,
            bg=bg
        )

        bottom_frame.pack(
            side="bottom",
            fill="x",
            pady=(5, 12)
        )
        
        # Restart button
        restart_button = tk.Button(
            bottom_frame,
            text="RESTART",
            command=self.restart_game,
            font=("Arial", 12, "bold"),
            bg=self.controller.COLORS["sky_blue"],
            fg=self.controller.COLORS["navy"],
            activebackground=self.controller.COLORS["light_blue"],
            relief="flat",
            bd=0,
            cursor="hand2",
            width=18,
            height=2
        )

        restart_button.pack(side="left", expand=True)

        # Back to Menu button
        back_button = tk.Button(
            bottom_frame,
            text="BACK TO MENU",
            command=self.back_to_menu,
            font=("Arial", 12, "bold"),
            bg=self.controller.COLORS["soft_blue"],
            fg=self.controller.COLORS["white"],
            activebackground=self.controller.COLORS["sky_blue"],
            activeforeground=self.controller.COLORS["navy"],
            relief="flat",
            bd=0,
            cursor="hand2",
            width=18,
            height=2
        )
        
        back_button.pack(side="left", expand=True)
        self.update_timer()

    def on_card_click(self, card_id):

        selected = self.controller.game.select_card(card_id)

        if not selected:
            return

        card = self.controller.game.get_card(card_id)

        self.card_buttons[card_id].config(
            text=card.value,
            bg=self.controller.COLORS["sky_blue"]
        )

        self.update_stats()

        if self.controller.game.second_card is not None:

            result = self.controller.game.check_match()

            if result == "match":
                self.score_manager.add_match()
                self.update_stats()

                if self.controller.game.is_game_over():
                    self.finish_game()

            elif result == "mismatch":

                self.score_manager.add_mismatch()
                self.update_stats()

                self.mismatch_job = self.controller.root.after(
                    1000,
                    self.hide_mismatched_cards
                )


    def finish_game(self):
        self.stop_timer()

        result = GameResult(
            self.controller.game,
            self.score_manager.get_score()
        )

        self.controller.leaderboard_screen.leaderboard_manager.add_result(
            result.to_dict()
        )

        self.controller.result_screen.show_result(result)
    def hide_mismatched_cards(self):

        self.mismatch_job = None

        if not self.screen_active:
            return

        game = self.controller.game

        first_card = game.first_card
        second_card = game.second_card

        if first_card is None or second_card is None:
            return

        first_id = first_card.card_id
        second_id = second_card.card_id

        game.hide_unmatched_cards()

        self.card_buttons[first_id].config(
            text="?",
            bg=self.controller.COLORS["light_blue"]
        )

        self.card_buttons[second_id].config(
            text="?",
            bg=self.controller.COLORS["light_blue"]
        )
    def update_stats(self):

        game = self.controller.game

        elapsed_time = int(game.get_elapsed_time())

        self.score_manager.update_time(elapsed_time)

        self.stats_label.config(
            text=(
                f"Time: {elapsed_time}s   |   "
                f"Attempts: {game.attempts}   |   "
                f"Matched: {game.matched_pairs}/{game.total_pairs}"
            )
        )

        self.score_label.config(
            text=f"Score: {self.score_manager.get_score()}"
        )

    def update_timer(self):

        # Stop if gameplay screen is no longer active
        if not self.screen_active:
            self.timer_job = None
            return

        # Stop if the game is finished
        if self.controller.game.is_game_over():
            self.timer_job = None
            return

        self.update_stats()

        self.timer_job = self.controller.root.after(
            1000,
            self.update_timer
        )

    def restart_game(self):

        self.stop_timer()
        self.controller.game.restart()
        self.show_gameplay()


    def stop_timer(self):

        self.screen_active = False

        if self.timer_job is not None:
            self.controller.root.after_cancel(self.timer_job)
            self.timer_job = None

        if self.mismatch_job is not None:
            self.controller.root.after_cancel(self.mismatch_job)
            self.mismatch_job = None


    def back_to_menu(self):
        self.stop_timer()
        self.controller.menu_screen.show_main_menu()

   