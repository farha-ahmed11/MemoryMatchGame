
import tkinter as tk
import textwrap


class ResultScreen:

    def __init__(self, controller):
        self.controller = controller
        self.info_canvas = None

    def show_result(self, result):

        content = self.controller.create_screen()

        background_color = self.controller.COLORS["background"]

        content.configure(bg=background_color)

        # Game completed title
        tk.Label(
            content,
            text="🎉 Game Completed!",
            font=("Arial", 22, "bold"),
            bg=background_color,
            fg="white"
        ).pack(pady=(8, 5))

        # Buttons - fixed at the bottom
        buttons_frame = tk.Frame(
            content,
            bg=background_color
        )

        buttons_frame.pack(
            side="bottom",
            fill="x",
            pady=5
        )

        self.controller.create_button(
            buttons_frame,
            "Play Again",
            self.play_again,
            primary=True
        ).pack(pady=3)

        self.controller.create_button(
            buttons_frame,
            "Back to Main Menu",
            self.back_to_menu
        ).pack(pady=3)

        # Final Score - fixed above buttons
        score_frame = tk.Frame(
            content,
            bg=background_color
        )

        score_frame.pack(
            side="bottom",
            fill="x",
            pady=(3, 5)
        )

        tk.Label(
            score_frame,
            text=f"Final Score: {result.score}",
            font=("Arial", 17, "bold"),
            bg=background_color,
            fg=self.controller.COLORS["white"]
        ).pack()

        # Scrollable results container
        info_container = tk.Frame(
            content,
            bg=background_color
        )

        info_container.pack(
            fill="both",
            expand=True,
            pady=10
        )

        # Canvas
        self.info_canvas = tk.Canvas(
            info_container,
            bg=background_color,
            highlightthickness=0
        )

        self.info_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Scrollbar - same implementation as Leaderboard
        scrollbar = tk.Scrollbar(
            info_container,
            orient="vertical",
            command=self.info_canvas.yview
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.info_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        # Frame inside canvas
        self.result_frame = tk.Frame(
            self.info_canvas,
            bg=background_color
        )

        self.canvas_window = self.info_canvas.create_window(
            (0, 0),
            window=self.result_frame,
            anchor="nw"
        )

        # Update scroll region when content changes
        self.result_frame.bind(
            "<Configure>",
            lambda event: self.info_canvas.configure(
                scrollregion=self.info_canvas.bbox("all")
            )
        )

        # Keep inner frame width equal to canvas width
        self.info_canvas.bind(
            "<Configure>",
            lambda event: self.info_canvas.itemconfigure(
                self.canvas_window,
                width=event.width
            )
        )

        # Enable mouse-wheel scrolling
        self.info_canvas.bind(
            "<Enter>",
            self.bind_mousewheel
        )

        self.info_canvas.bind(
            "<Leave>",
            self.unbind_mousewheel
        )

        # Result information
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
            )
        ]

        # Display result information
        for label_text, value in result_data:

            if label_text == "Player Name":

                displayed_name = textwrap.fill(
                    str(value),
                    width=28,
                    break_long_words=True,
                    break_on_hyphens=False
                )

                display_text = f"{label_text}:\n{displayed_name}"

            else:
                display_text = f"{label_text}:  {value}"

            tk.Label(
                self.result_frame,
                text=display_text,
                font=("Arial", 14),
                bg=background_color,
                fg="white",
                wraplength=330,
                justify="center"
            ).pack(
                pady=5,
                padx=5
            )

        self.info_canvas.yview_moveto(0)

    def bind_mousewheel(self, event):

        self.info_canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

    def unbind_mousewheel(self, event):

        self.info_canvas.unbind_all("<MouseWheel>")

    def on_mousewheel(self, event):

        self.info_canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    def play_again(self):

        self.controller.start_game(
            self.controller.player,
            self.controller.difficulty
        )

    def back_to_menu(self):

        self.controller.menu_screen.show_main_menu()
