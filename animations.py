# animations.py
from __future__ import annotations

from pathlib import Path
from typing import Sequence

import tkinter as tk
from PIL import Image, ImageTk


class AnimationManager:
    """Loads and displays pet animation frames."""

    FRAME_DELAY_MS = 120

    def __init__(self, root: tk.Tk, image_label: tk.Label, assets_dir: Path, avatar: str = "water_drop", size: int = 180) -> None:
        self.root = root
        self.image_label = image_label
        self.assets_dir = assets_dir / avatar
        self.size = size

        self._after_id: str | None = None
        self._current_frames: list[ImageTk.PhotoImage] = []
        self._frame_index = 0

        self.idle = self._load_image("idle.png")
        self.happy = self._load_image("happy.png")
        self.angry = self._load_image("angry.png")

        # Try to load blink cycle frames (idle1, idle2, idle3)
        self.idle_frames = self._try_load_frames(
            ["idle1.png", "idle2.png", "idle3.png", "idle2.png", "idle1.png"]
        )

        # Support 8-frame or 4-frame walk cycles
        walk_in_names = [f"walk_in{i}.png" for i in range(1, 9)]
        walk_out_names = [f"walk_out{i}.png" for i in range(1, 9)]
        self.walk_in_frames = self._try_load_frames(walk_in_names) or self._load_frames(
            ["walk_in1.png", "walk_in2.png", "walk_in3.png", "walk_in4.png"]
        )
        self.walk_out_frames = self._try_load_frames(walk_out_names) or self._load_frames(
            ["walk_out1.png", "walk_out2.png", "walk_out3.png", "walk_out4.png"]
        )

    def _load_image(self, filename: str) -> ImageTk.PhotoImage:
        path = self.assets_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"Missing asset: {path}")

        image = Image.open(path).convert("RGBA")
        image = image.resize((self.size, self.size), Image.LANCZOS)

        return ImageTk.PhotoImage(image)

    def _load_frames(self, filenames: Sequence[str]) -> list[ImageTk.PhotoImage]:
        return [self._load_image(filename) for filename in filenames]

    def _try_load_frames(self, filenames: Sequence[str]) -> list[ImageTk.PhotoImage] | None:
        """Try to load frames, return None if any are missing."""
        frames = []
        for f in filenames:
            path = self.assets_dir / f
            if not path.exists():
                return None
            image = Image.open(path).convert("RGBA").resize((self.size, self.size), Image.LANCZOS)
            frames.append(ImageTk.PhotoImage(image))
        return frames

    def _set_image(self, image: ImageTk.PhotoImage) -> None:
        self.image_label.configure(image=image)
        self.image_label.image = image

    def _play_loop(self) -> None:
        if not self._current_frames:
            return

        self._set_image(self._current_frames[self._frame_index])
        self._frame_index = (self._frame_index + 1) % len(self._current_frames)
        self._after_id = self.root.after(self.FRAME_DELAY_MS, self._play_loop)

    def _start_loop(self, frames: list[ImageTk.PhotoImage]) -> None:
        self.stop()
        self._current_frames = frames
        self._frame_index = 0
        self._play_loop()

    BLINK_DELAY_MS = 800  # Slower cycle for idle blink

    def play_walk_in(self) -> None:
        self._start_loop(self.walk_in_frames)

    def play_walk_out(self) -> None:
        self._start_loop(self.walk_out_frames)

    def set_idle(self) -> None:
        self.stop()
        if self.idle_frames:
            self._current_frames = self.idle_frames
            self._frame_index = 0
            self._play_blink()
        else:
            self._set_image(self.idle)

    def _play_blink(self) -> None:
        if not self._current_frames:
            return
        self._set_image(self._current_frames[self._frame_index])
        self._frame_index = (self._frame_index + 1) % len(self._current_frames)
        self._after_id = self.root.after(self.BLINK_DELAY_MS, self._play_blink)

    def set_happy(self) -> None:
        self.stop()
        self._set_image(self.happy)

    def set_angry(self) -> None:
        self.stop()
        self._set_image(self.angry)

    def stop(self) -> None:
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None