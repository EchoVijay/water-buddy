# settings_window.py
from __future__ import annotations

import os
import sys
import tkinter as tk
from typing import Callable

import customtkinter as ctk

from settings import Settings, save_settings, AVAILABLE_AVATARS


class SettingsWindow(tk.Toplevel):
    """Settings dialog for customizing Water Buddy."""

    def __init__(self, master: tk.Tk, settings: Settings, on_apply: Callable[[], None], on_close: Callable[[], None] | None = None) -> None:
        super().__init__(master)
        self.settings = settings
        self.on_apply = on_apply
        self.on_close = on_close or (lambda: self.master.destroy())

        self.title("Water Buddy Settings")
        self.geometry("480x750")
        self.resizable(False, False)
        self.attributes("-topmost", True)
        self.configure(bg="#f0f0f0")
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        self._build_ui()

    def _build_ui(self) -> None:
        pad = {"padx": 16, "pady": (8, 0)}

        # --- Avatar Section ---
        ctk.CTkLabel(self, text="Avatar", font=("Consolas", 15, "bold")).pack(**pad, anchor="w")

        # Reverse lookup: folder name -> display name
        current_display = next(
            (k for k, v in AVAILABLE_AVATARS.items() if v == self.settings.avatar),
            "Water Drop",
        )
        self.avatar_var = tk.StringVar(value=current_display)
        avatar_dropdown = ctk.CTkOptionMenu(
            self,
            variable=self.avatar_var,
            values=list(AVAILABLE_AVATARS.keys()),
            width=250,
        )
        avatar_dropdown.pack(padx=16, pady=6, anchor="w")

        # --- Messages Section ---
        ctk.CTkLabel(self, text="Messages", font=("Consolas", 15, "bold")).pack(**pad, anchor="w")

        ctk.CTkLabel(self, text="Entry Message:").pack(padx=16, pady=(6, 0), anchor="w")
        self.entry_msg = ctk.CTkEntry(self, width=420)
        self.entry_msg.insert(0, self.settings.entry_message)
        self.entry_msg.pack(padx=16, pady=2)

        ctk.CTkLabel(self, text="Yes (Confirm) Message:").pack(padx=16, pady=(6, 0), anchor="w")
        self.yes_msg = ctk.CTkEntry(self, width=420)
        self.yes_msg.insert(0, self.settings.yes_message)
        self.yes_msg.pack(padx=16, pady=2)

        ctk.CTkLabel(self, text="Snooze Message:").pack(padx=16, pady=(6, 0), anchor="w")
        self.snooze_msg = ctk.CTkEntry(self, width=420)
        self.snooze_msg.insert(0, self.settings.snooze_message)
        self.snooze_msg.pack(padx=16, pady=2)

        # --- Buttons Section ---
        ctk.CTkLabel(self, text="Button Labels", font=("Consolas", 15, "bold")).pack(**pad, anchor="w")

        ctk.CTkLabel(self, text="Yes Button Text:").pack(padx=16, pady=(6, 0), anchor="w")
        self.yes_btn_text = ctk.CTkEntry(self, width=420)
        self.yes_btn_text.insert(0, self.settings.yes_button_text)
        self.yes_btn_text.pack(padx=16, pady=2)

        ctk.CTkLabel(self, text="Snooze Button Text (use {n} for duration):").pack(padx=16, pady=(6, 0), anchor="w")
        self.snooze_btn_text = ctk.CTkEntry(self, width=420)
        self.snooze_btn_text.insert(0, self.settings.snooze_button_text)
        self.snooze_btn_text.pack(padx=16, pady=2)

        # --- Timers Section ---
        ctk.CTkLabel(self, text="Timers", font=("Consolas", 15, "bold")).pack(**pad, anchor="w")

        timer_frame = ctk.CTkFrame(self, fg_color="transparent")
        timer_frame.pack(padx=16, pady=6, fill="x")

        ctk.CTkLabel(timer_frame, text="Reminder Interval (minutes):").grid(row=0, column=0, sticky="w")
        self.reminder_min = ctk.CTkEntry(timer_frame, width=80)
        self.reminder_min.insert(0, str(self.settings.reminder_interval_min))
        self.reminder_min.grid(row=0, column=1, padx=10)

        ctk.CTkLabel(timer_frame, text="Snooze Interval (minutes):").grid(row=1, column=0, sticky="w", pady=(8, 0))
        self.snooze_min = ctk.CTkEntry(timer_frame, width=80)
        self.snooze_min.insert(0, str(self.settings.snooze_interval_min))
        self.snooze_min.grid(row=1, column=1, padx=10, pady=(8, 0))

        # --- Size Section ---
        ctk.CTkLabel(self, text="Avatar Size", font=("Consolas", 15, "bold")).pack(padx=16, pady=(8, 0), anchor="w")

        size_frame = ctk.CTkFrame(self, fg_color="transparent")
        size_frame.pack(padx=16, pady=6, fill="x")

        self.size_var = tk.IntVar(value=self.settings.avatar_size)
        ctk.CTkLabel(size_frame, text="Size (120-280):").grid(row=0, column=0, sticky="w")
        self.size_slider = ctk.CTkSlider(size_frame, from_=120, to=280, variable=self.size_var, width=200)
        self.size_slider.grid(row=0, column=1, padx=10)
        self.size_label = ctk.CTkLabel(size_frame, text=str(self.settings.avatar_size))
        self.size_label.grid(row=0, column=2)
        self.size_var.trace_add("write", lambda *_: self.size_label.configure(text=str(self.size_var.get())))

        # --- Close Permanently ---
        self.close_var = tk.BooleanVar(value=False)
        ctk.CTkCheckBox(
            self, text="Close app permanently (stop reminders)",
            variable=self.close_var,
        ).pack(padx=16, pady=(12, 0), anchor="w")

        # --- Action Buttons ---
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=20)

        ctk.CTkButton(
            btn_frame,
            text="Apply",
            width=120,
            fg_color="#6bd17b",
            hover_color="#58bd67",
            text_color="#1d2a1f",
            command=self._apply,
        ).grid(row=0, column=0, padx=10)

        ctk.CTkButton(
            btn_frame,
            text="Cancel",
            width=120,
            fg_color="#ff7b7b",
            hover_color="#e06060",
            text_color="#2a1d1d",
            command=self.destroy,
        ).grid(row=0, column=1, padx=10)

    def _apply(self) -> None:
        try:
            reminder_min = max(1, int(self.reminder_min.get()))
        except ValueError:
            reminder_min = self.settings.reminder_interval_min

        try:
            snooze_min = max(1, int(self.snooze_min.get()))
        except ValueError:
            snooze_min = self.settings.snooze_interval_min

        new_settings = Settings(
            entry_message=self.entry_msg.get() or self.settings.entry_message,
            yes_message=self.yes_msg.get() or self.settings.yes_message,
            snooze_message=self.snooze_msg.get() or self.settings.snooze_message,
            yes_button_text=self.yes_btn_text.get() or self.settings.yes_button_text,
            snooze_button_text=self.snooze_btn_text.get() or self.settings.snooze_button_text,
            reminder_interval_min=reminder_min,
            snooze_interval_min=snooze_min,
            avatar=AVAILABLE_AVATARS.get(self.avatar_var.get(), self.settings.avatar),
            avatar_size=self.size_var.get(),
        )

        save_settings(new_settings)

        if self.close_var.get():
            self.on_close()
        else:
            self.on_apply()
