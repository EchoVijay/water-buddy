# reminder.py
from __future__ import annotations

import tkinter as tk
from typing import Callable


class ReminderManager:
    """Manages reminder and snooze timers through tkinter's event loop."""

    def __init__(
        self,
        root: tk.Tk,
        on_reminder: Callable[[], None],
        reminder_interval_ms: int = 2700000,
        snooze_interval_ms: int = 300000,
    ) -> None:
        self.root = root
        self.on_reminder = on_reminder
        self.reminder_interval_ms = reminder_interval_ms
        self.snooze_interval_ms = snooze_interval_ms
        self._timer_id: str | None = None

    def start_initial_timer(self) -> None:
        """Start the reminder timer."""
        self.cancel()

        self._timer_id = self.root.after(
            self.reminder_interval_ms,
            self._trigger,
        )

    def start_snooze_timer(self) -> None:
        """Start the snooze timer."""
        self.cancel()

        self._timer_id = self.root.after(
            self.snooze_interval_ms,
            self._trigger,
        )

    def cancel(self) -> None:
        """Cancel any currently active timer."""
        if self._timer_id is not None:
            self.root.after_cancel(self._timer_id)
            self._timer_id = None

    def _trigger(self) -> None:
        """Execute the reminder callback."""
        self._timer_id = None
        self.on_reminder()