# ui.py
from __future__ import annotations


import tkinter as tk
from typing import Callable

import customtkinter as ctk


class DesktopPetUI:
    """Builds the transparent always-on-top desktop pet window."""

    TRANSPARENT_COLOR = "#ff00ff"
    BUBBLE_BG = "#fff7df"
    BUBBLE_BORDER = "#3b2f2f"
    TEXT_COLOR = "#2d2525"

    WINDOW_WIDTH = 360
    WINDOW_HEIGHT = 360
    PET_AREA_HEIGHT = 220

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.on_yes: Callable[[], None] | None = None
        self.on_snooze: Callable[[], None] | None = None
        self.on_settings: Callable[[], None] | None = None

        self._configure_window()
        self._build_layout()

    def _configure_window(self) -> None:
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)

        self.root.wm_attributes(
            "-transparentcolor",
            self.TRANSPARENT_COLOR
        )

        self.root.configure(bg=self.TRANSPARENT_COLOR)
        self.root.withdraw()

    def _build_layout(self) -> None:
        self.container = tk.Frame(self.root, bg=self.TRANSPARENT_COLOR)
        self.container.pack(fill="both", expand=True)

        self.bubble_frame = tk.Frame(
            self.container,
            bg=self.BUBBLE_BG,
            highlightbackground=self.BUBBLE_BORDER,
            highlightthickness=3,
            bd=0,
            padx=6,
            pady=6,
        )
        self.bubble_frame.pack(side="top", pady=(8, 0))

        self.message_label = tk.Label(
            self.bubble_frame,
            text="",
            font=("Consolas", 13, "bold"),
            fg=self.TEXT_COLOR,
            bg=self.BUBBLE_BG,
            padx=14,
            pady=10,
            wraplength=320,
            justify="center",
        )
        self.message_label.pack()

        self.button_frame = tk.Frame(self.bubble_frame, bg=self.BUBBLE_BG)
        self.button_frame.pack(pady=(0, 10))

        self.yes_button = ctk.CTkButton(
            self.button_frame,
            text="Yes",
            width=88,
            height=30,
            corner_radius=0,
            fg_color="#6bd17b",
            hover_color="#58bd67",
            text_color="#1d2a1f",
            command=self._handle_yes,
        )
        self.yes_button.grid(row=0, column=0, padx=5)

        self.snooze_button = ctk.CTkButton(
            self.button_frame,
            text="Remind Me In 5 Min",
            width=150,
            height=30,
            corner_radius=0,
            fg_color="#8fd3ff",
            hover_color="#72bdea",
            text_color="#182936",
            command=self._handle_snooze,
        )
        self.snooze_button.grid(row=0, column=1, padx=5)

        self.settings_button = ctk.CTkButton(
            self.button_frame,
            text="\u2699",
            width=36,
            height=30,
            corner_radius=0,
            fg_color="#e0e0e0",
            hover_color="#c0c0c0",
            text_color="#333333",
            command=self._handle_settings,
        )
        self.settings_button.grid(row=0, column=2, padx=5)

        self.image_label = tk.Label(
            self.container,
            bg=self.TRANSPARENT_COLOR,
            bd=0,
            highlightthickness=0,
        )
        self.image_label.pack(side="bottom", pady=(0, 8))

        self.hide_bubble()

    def _handle_yes(self) -> None:
        if self.on_yes is not None:
            self.on_yes()

    def _handle_snooze(self) -> None:
        if self.on_snooze is not None:
            self.on_snooze()

    def _handle_settings(self) -> None:
        if self.on_settings is not None:
            self.on_settings()

    def set_button_handlers(
        self,
        on_yes: Callable[[], None],
        on_snooze: Callable[[], None],
        on_settings: Callable[[], None] | None = None,
    ) -> None:
        self.on_yes = on_yes
        self.on_snooze = on_snooze
        self.on_settings = on_settings

    def show(self) -> None:
        self.root.deiconify()
        self.root.lift()
        self.root.attributes("-topmost", True)

    def hide(self) -> None:
        self.root.withdraw()

    def set_position(self, x: int, y: int) -> None:
        self.root.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}+{x}+{y}")

    def screen_width(self) -> int:
        return self.root.winfo_screenwidth()

    def screen_height(self) -> int:
        return self.root.winfo_screenheight()

    def window_width(self) -> int:
        return self.WINDOW_WIDTH

    def window_height(self) -> int:
        return self.WINDOW_HEIGHT

    def show_question(self, message: str = "\U0001f4a7 Hey Vijay! Did you drink water?") -> None:
        self.set_message(message)
        self.show_buttons()
        self.show_bubble()

    def show_good_job(self, message: str = "\u2728 Good job!") -> None:
        self.set_message(message)
        self.hide_buttons()
        self.show_bubble()

    def show_come_back(self, message: str = "\U0001f624 Fine... I'll come back.") -> None:
        self.set_message(message)
        self.hide_buttons()
        self.show_bubble()

    def update_button_labels(self, yes_text: str, snooze_text: str) -> None:
        self.yes_button.configure(text=yes_text)
        self.snooze_button.configure(text=snooze_text)

    def set_message(self, message: str) -> None:
        self.message_label.configure(text=message)

    def show_buttons(self) -> None:
        self.button_frame.pack(pady=(0, 10))

    def hide_buttons(self) -> None:
        self.button_frame.pack_forget()

    def show_bubble(self) -> None:
        self.bubble_frame.pack(side="top", pady=(8, 0))

    def hide_bubble(self) -> None:
        self.bubble_frame.pack_forget()