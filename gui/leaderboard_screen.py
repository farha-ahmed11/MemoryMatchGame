
import tkinter as tk
from pathlib import Path

from managers.leaderboard_manager import LeaderboardManager


class LeaderboardScreen:

    def __init__(self, controller):
        self.controller = controller

        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "leaderboard.json"
        )

        self.leaderboard_manager = LeaderboardManager(file_path)

    def show_leaderboard(self):

        content = self.controller.create_screen()

        # Screen title
        tk.Label(
            content,
            text="LEADERBOARD",
            font=("Arial", 22, "bold"),
            bg=self.controller.COLORS["white"],
            fg=self.controller.COLORS["navy"]
        ).pack(pady=(15, 15))

        difficulty_frame = tk.Frame(
            content,
            bg=self.controller.COLORS["white"]
        )

        difficulty_frame.pack(pady=5)

        # Store selected difficulty and buttons
        self.selected_difficulty = "easy"
        self.difficulty_buttons = {}

        # Difficulty buttons
        for difficulty in ["easy", "medium", "hard"]:

            button = tk.Button(
                difficulty_frame,
                text=difficulty.upper(),
                command=lambda d=difficulty: self.show_results(d),
                font=("Arial", 9, "bold"),
                bg=self.controller.COLORS["navy"]
                if difficulty == "easy"
                else self.controller.COLORS["light_blue"],
                fg=self.controller.COLORS["white"]
                if difficulty == "easy"
                else self.controller.COLORS["navy"],
                relief="flat",
                cursor="hand2",
                padx=15,
                pady=7
            )

            button.pack(side="left", padx=5)

            self.difficulty_buttons[difficulty] = button

        # Scrollable results container
        results_container = tk.Frame(
            content,
            bg=self.controller.COLORS["white"]
        )

        results_container.pack(
            fill="both",
            expand=True,
            pady=10
        )

        # Canvas
        self.results_canvas = tk.Canvas(
            results_container,
            bg=self.controller.COLORS["white"],
            highlightthickness=0
        )

        self.results_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Scrollbar
        scrollbar = tk.Scrollbar(
            results_container,
            orient="vertical",
            command=self.results_canvas.yview
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.results_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        # Frame inside canvas
        self.results_frame = tk.Frame(
            self.results_canvas,
            bg=self.controller.COLORS["white"]
        )

        self.canvas_window = self.results_canvas.create_window(
            (0, 0),
            window=self.results_frame,
            anchor="nw"
        )

        # Update scroll region when results change
        self.results_frame.bind(
            "<Configure>",
            lambda event: self.results_canvas.configure(
                scrollregion=self.results_canvas.bbox("all")
            )
        )

        # Keep inner frame width equal to canvas width
        self.results_canvas.bind(
            "<Configure>",
            lambda event: self.results_canvas.itemconfigure(
                self.canvas_window,
                width=event.width
            )
        )

        # Enable mouse-wheel scrolling
        self.results_canvas.bind(
            "<Enter>",
            self.bind_mousewheel
        )

        self.results_canvas.bind(
            "<Leave>",
            self.unbind_mousewheel
        )

        # Show Easy leaderboard by default
        self.show_results("easy")

        # Back to menu - fixed outside scrollable area
        self.controller.create_button(
            content,
            "BACK TO MENU",
            self.controller.menu_screen.show_main_menu
        ).pack(pady=(5, 0))

    def bind_mousewheel(self, event):

        self.results_canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

    def unbind_mousewheel(self, event):

        self.results_canvas.unbind_all(
            "<MouseWheel>"
        )

    def on_mousewheel(self, event):

        self.results_canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    def format_player_name(self, name, max_length=14):

        if len(name) > max_length:
            return name[:max_length - 3] + "..."

        return name

    def show_results(self, difficulty):

        # Update selected difficulty
        self.selected_difficulty = difficulty

        # Change button colors
        for name, button in self.difficulty_buttons.items():

            if name == difficulty:
                button.config(
                    bg=self.controller.COLORS["navy"],
                    fg=self.controller.COLORS["white"]
                )

            else:
                button.config(
                    bg=self.controller.COLORS["light_blue"],
                    fg=self.controller.COLORS["navy"]
                )

        # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        results = self.leaderboard_manager.get_leaderboard(difficulty)

        if not results:

            tk.Label(
                self.results_frame,
                text="No results available yet.",
                font=("Arial", 11),
                bg=self.controller.COLORS["white"],
                fg=self.controller.COLORS["muted"]
            ).pack(pady=20)

            self.results_canvas.yview_moveto(0)

            return

        # Configure equal column widths
        for column in range(5):

            self.results_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="leaderboard_columns"
            )

        # Table headers
        headers = ["Rank", "Player", "Score", "Time", "Attempts"]

        for column, header in enumerate(headers):

            tk.Label(
                self.results_frame,
                text=header,
                font=("Arial", 9, "bold"),
                bg=self.controller.COLORS["navy"],
                fg=self.controller.COLORS["white"],
                padx=5,
                pady=7
            ).grid(
                row=0,
                column=column,
                sticky="nsew"
            )

        # Display leaderboard results
        for row, result in enumerate(results, start=1):

            values = [
                row,
                self.format_player_name(result["player_name"]),
                result["score"],
                f'{int(result["elapsed_time"] // 60):02d}:{int(result["elapsed_time"] % 60):02d}',
                result["attempts"]
            ]

            for column, value in enumerate(values):

                tk.Label(
                    self.results_frame,
                    text=value,
                    font=("Arial", 9),
                    bg=self.controller.COLORS["light_blue"],
                    fg=self.controller.COLORS["navy"],
                    padx=5,
                    pady=7,
                    anchor="center"
                ).grid(
                    row=row,
                    column=column,
                    sticky="nsew"
                )

        # Return to the top when changing difficulty
        self.results_canvas.yview_moveto(0)
