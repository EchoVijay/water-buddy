# settings.py
from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, field
from pathlib import Path

# Set DEBUG=1 environment variable to use short timers for development
DEBUG = os.environ.get("DEBUG", "0") == "1"

SETTINGS_FILE = Path(__file__).resolve().parent / "settings.json"

# Debug overrides
DEBUG_REMINDER_MS = 60_000   # 1 minute
DEBUG_SNOOZE_MS = 15_000     # 15 seconds


AVAILABLE_AVATARS = {
    "Water Drop": "water_drop",
    "Batman": "batman",
    "Iron Man": "ironman",
    "Captain America": "captain_america",
    "Vecna": "vecna",
}


@dataclass
class Settings:
    entry_message: str = "\U0001f4a7 Hey Vijay! Did you drink water?"
    yes_message: str = "\u2728 Good job!"
    snooze_message: str = "\U0001f624 Fine... I'll come back."
    yes_button_text: str = "Yes"
    snooze_button_text: str = "Remind Me In {n} Min"
    reminder_interval_min: int = 45
    snooze_interval_min: int = 5
    avatar: str = "water_drop"
    avatar_size: int = 180  # pixels (range 120-280)

    @property
    def reminder_interval_ms(self) -> int:
        if DEBUG:
            return DEBUG_REMINDER_MS
        return self.reminder_interval_min * 60_000

    @property
    def snooze_interval_ms(self) -> int:
        if DEBUG:
            return DEBUG_SNOOZE_MS
        return self.snooze_interval_min * 60_000

    @property
    def formatted_snooze_button(self) -> str:
        if self.snooze_interval_min >= 60:
            hours = self.snooze_interval_min // 60
            mins = self.snooze_interval_min % 60
            if mins:
                return self.snooze_button_text.replace("{n}", f"{hours}h {mins}m")
            return self.snooze_button_text.replace("{n}", f"{hours} Hour")
        return self.snooze_button_text.replace("{n}", str(self.snooze_interval_min))


def load_settings() -> Settings:
    if SETTINGS_FILE.exists():
        try:
            data = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
            return Settings(**{k: v for k, v in data.items() if k in Settings.__dataclass_fields__})
        except (json.JSONDecodeError, TypeError):
            pass
    return Settings()


def save_settings(settings: Settings) -> None:
    SETTINGS_FILE.write_text(
        json.dumps(asdict(settings), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
