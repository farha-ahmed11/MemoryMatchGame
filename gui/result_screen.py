import tkinter as tk


class ResultScreen:

    def __init__(self, controller):
        self.controller = controller

    def show_result(self, result):

        content = self.controller.create_screen()

        # Set the screen background color
        background_color = self.controller.COLORS["background"]
        content.configure(bg=background_color)

        # Game completed title
        tk.Label(
            content,
            text="🎉 Game Completed!",
            font=("Arial", 24, "bold"),
            bg=background_color,
            fg="white"
        ).pack(pady=10)

        # Result information frame
        result_frame = tk.Frame(
            content,
            bg=background_color
        )
        result_frame.pack(pady=10)

        result_data = [
            ("Player Name", result.player_name),
            ("Difficulty", result.difficulty.capitalize()),
            (
                "Time",
                f"{int(result.elapsed_time // 60):02d}:"
                f"{int(result.elapsed_time % 60):02d}"
            ),
            ("Attempts", result.attempts),
            (
                "Matched Pairs",
                f"{result.matched_pairs} / "
                f"{self.controller.game.total_pairs}"
            ),
            ("Final Score", result.score)
        ]

        # Display result information
        for label_text, value in result_data:

            tk.Label(
                result_frame,
                text=f"{label_text}:  {value}",
                font=("Arial", 16),
                bg=background_color,
                fg="white"
            ).pack(pady=4)

        # Buttons frame
        buttons_frame = tk.Frame(
            content,
            bg=background_color
        )
        buttons_frame.pack(pady=8)

        # Play Again button
        self.controller.create_button(
            buttons_frame,
            "Play Again",
            self.play_again,
            primary=True
        ).pack(pady=4)

        # Back to Main Menu button
        self.controller.create_button(
            buttons_frame,
            "Back to Main Menu",
            self.back_to_menu
        ).pack(pady=4)

    def play_again(self):

        self.controller.start_game(
            self.controller.player,
            self.controller.difficulty
        )

    def back_to_menu(self):

        self.controller.menu_screen.show_main_menu()