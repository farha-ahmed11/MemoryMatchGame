import tkinter as tk

from game.game import MemoryGame
from gui.gameplay_screen import GameplayScreen
from gui.leaderboard_screen import LeaderboardScreen
from gui.menu_screen import MenuScreen
from gui.result_screen import ResultScreen

class MemoryGameGUI:
    """Main application window for the Memory Match Game."""

    COLORS = {
        "background": "#14283F",
        "navy": "#253D59",
        "dark_blue": "#1B344F",
        "sky_blue": "#A8D0E6",
        "soft_blue": "#477D9E",
        "light_blue": "#D8ECF7",
        "white": "#FFFFFF",
        "muted": "#7895AA",
    }

    PANEL_WIDTH = 450
    PANEL_HEIGHT = 500

    def __init__(self, root):
        self.root = root

        self.root.title("Memory Match Game")
        self.root.geometry("900x700")
        self.root.minsize(800, 700)
        self.root.configure(bg=self.COLORS["background"])

        self.menu_screen = MenuScreen(self)
        self.gameplay_screen = GameplayScreen(self)
        self.leaderboard_screen = LeaderboardScreen(self)
        self.result_screen = ResultScreen(self)

        self.menu_screen.show_main_menu()

    # ---------------------------------
    # Screen management
    # ---------------------------------

    def clear_screen(self):
        """Remove all widgets from the current screen."""

        for widget in self.root.winfo_children():
            widget.destroy()

    def create_screen(self):
        """Create a screen with a fixed-size centered panel."""

        self.clear_screen()

        canvas = tk.Canvas(
            self.root,
            bg=self.COLORS["background"],
            highlightthickness=0
        )

        canvas.pack(fill="both", expand=True)

        panel = canvas.create_rectangle(
            0, 0,
            self.PANEL_WIDTH, self.PANEL_HEIGHT,
            fill=self.COLORS["white"],
            outline=""
        )

        top_decoration = canvas.create_rectangle(
            0, 0,
            self.PANEL_WIDTH, 10,
            fill=self.COLORS["sky_blue"],
            outline=""
        )

        content = tk.Frame(
            canvas,
            bg=self.COLORS["white"]
        )

        content_window = canvas.create_window(
            0, 0,
            window=content,
            width=390,
            height=460
        )

        def resize_layout(event):
            width = event.width
            height = event.height

            center_x = width / 2
            center_y = height / 2

            left = center_x - self.PANEL_WIDTH / 2
            top = center_y - self.PANEL_HEIGHT / 2

            # Keep the panel centered
            canvas.coords(
                panel,
                left, top,
                left + self.PANEL_WIDTH,
                top + self.PANEL_HEIGHT
            )

            # Keep the top decoration aligned
            canvas.coords(
                top_decoration,
                left, top,
                left + self.PANEL_WIDTH,
                top + 10
            )

            # Keep content in the center
            canvas.coords(
                content_window,
                center_x,
                center_y
            )

            # Redraw background
            self.draw_background(canvas, width, height)

        canvas.bind("<Configure>", resize_layout)

        return content

    def create_gameplay_screen(self):
        self.clear_screen()

        canvas = tk.Canvas(
            self.root,
            bg=self.COLORS["background"],
            highlightthickness=0
        )
        canvas.pack(fill="both", expand=True)

        content = tk.Frame(
            canvas,
            bg=self.COLORS["background"]
        )

        content_window = canvas.create_window(
            0, 0,
            window=content,
            width=820,
            height=580
        )

        def resize_layout(event):
            width = event.width
            height = event.height

            canvas.coords(
                content_window,
                width / 2,
                height / 2
            )

            canvas.itemconfigure(
                content_window,
                width=max(100, width - 80),
                height=max(100, height - 60)
            )

            self.draw_background(canvas, width, height)

        canvas.bind("<Configure>", resize_layout)

        return content
    # ---------------------------------
    # Background decorations
    # ---------------------------------

    def draw_card(self, canvas, x, y, symbol):
        """Draw a decorative memory card."""

        width = 65
        height = 85

        # Shadow
        canvas.create_rectangle(
            x + 5, y + 5,
            x + width + 5, y + height + 5,
            fill="#102237",
            outline="",
            tags="background_decoration"
        )

        # Card body
        canvas.create_rectangle(
            x, y,
            x + width, y + height,
            fill=self.COLORS["sky_blue"],
            outline="#D8ECF7",
            width=2,
            tags="background_decoration"
        )

        # Symbol
        canvas.create_text(
            x + width / 2,
            y + height / 2,
            text=symbol,
            font=("Arial", 25, "bold"),
            fill=self.COLORS["navy"],
            tags="background_decoration"
        )

    def draw_background(self, canvas, width, height):
        """Draw decorative background elements."""

        canvas.delete("background_decoration")

        # Large circles
        canvas.create_oval(
            -120, -100, 220, 240,
            fill="#1D3A57",
            outline="",
            tags="background_decoration"
        )

        canvas.create_oval(
            width - 170, height - 170,
            width + 150, height + 150,
            fill="#1D3A57",
            outline="",
            tags="background_decoration"
        )

        canvas.create_oval(
            width - 170, -150,
            width + 20, 40,
            fill="#294B69",
            outline="",
            tags="background_decoration"
        )

        # Small dots
        dots = [
            (100, height * 0.50),
            (150, height * 0.60),
            (width - 130, height * 0.25),
            (width - 80, height * 0.35),
            (width - 170, height * 0.50),
            (180, height * 0.85),
            (width - 210, height * 0.85),
            (110, height * 0.20)
        ]

        for x, y in dots:
            canvas.create_oval(
                x, y, x + 7, y + 7,
                fill=self.COLORS["sky_blue"],
                outline="",
                tags="background_decoration"
            )

        # Floating cards
        self.draw_card(canvas, 55, height * 0.28, "A")
        self.draw_card(canvas, width - 120, height * 0.28, "B")

        self.draw_card(canvas, 55, height * 0.68, "C")
        self.draw_card(canvas, width - 120, height * 0.68, "D")

        # Keep decorations behind the panel
        canvas.tag_lower("background_decoration")

    # ---------------------------------
    # Button design
    # ---------------------------------

    def create_button(self, parent, text, command, primary=False):

        if primary:
            normal_bg = self.COLORS["soft_blue"]
            hover_bg = "#5B94B5"
            normal_fg = self.COLORS["white"]

        else:
            normal_bg = self.COLORS["light_blue"]
            hover_bg = self.COLORS["sky_blue"]
            normal_fg = self.COLORS["navy"]

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 12, "bold"),
            bg=normal_bg,
            fg=normal_fg,
            activebackground=hover_bg,
            activeforeground=normal_fg,
            relief="flat",
            bd=0,
            cursor="hand2",
            width=23,
            height=2
        )

        button.bind(
            "<Enter>",
            lambda event: button.configure(bg=hover_bg)
        )

        button.bind(
            "<Leave>",
            lambda event: button.configure(bg=normal_bg)
        )

        return button
    # ---------------------------------
    # Game management
    # ---------------------------------

    def start_game(self, player, difficulty):
        self.player = player
        self.difficulty = difficulty

        self.game = MemoryGame(self.player, self.difficulty)

        self.gameplay_screen.show_gameplay()

    # ---------------------------------
    # Exit
    # ---------------------------------

    def exit_game(self):

        self.root.destroy()

    