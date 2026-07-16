<p align="center">
  <img src="assets/water_drop/idle.png" width="80" alt="Water Buddy">
</p>

<h1 align="center">💧 Water Buddy</h1>

<p align="center">
  <strong>A fun desktop pet that reminds you to drink water!</strong><br>
  Walks onto your screen, asks if you drank water, then walks away. Simple. Effective. Cute.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue?style=flat-square&logo=python">
  <img src="https://img.shields.io/badge/platform-Windows-lightgrey?style=flat-square&logo=windows">
  <img src="https://img.shields.io/badge/graphics-Cairo%20Vector-orange?style=flat-square">
  <img src="https://img.shields.io/badge/license-Personal%20Use-green?style=flat-square">
</p>

---

## 🎬 How It Works

1. **Timer fires** → Your chosen character walks onto screen from the right
2. **Asks you** → "Hey! Did you drink water?" with **Yes** / **Snooze** / **⚙️ Settings** buttons
3. **You respond** →
   - ✅ **Yes** → Character celebrates, walks away, comes back in 45 min
   - 😤 **Snooze** → Character gets annoyed, walks away, comes back in 5 min
4. **Repeat** → Stay hydrated all day!

---

## 🦸 Choose Your Avatar

| Water Drop | Batman | Iron Man | Captain America | Vecna |
|:---:|:---:|:---:|:---:|:---:|
| 💧 | 🦇 | 🤖 | 🛡️ | 👹 |
| Classic cute | Dark Knight | Armored hero | Star-spangled | Stranger Things |

All avatars feature:
- **Cairo vector graphics** with gradients, anti-aliasing & glow effects
- **8-frame smooth walk cycle** with walking legs
- **Eye blink animation** in idle state
- **Mood reactions** — happy sparkles or angry marks

---

## ⚡ Quick Setup (One Command)

```bash
git clone https://github.com/EchoVijay/water-buddy.git
cd water-buddy
setup_and_run.bat
```

That's it! The script:
1. Installs Python dependencies
2. Generates avatar assets
3. Launches the app (opens Settings on first run)

---

## 📋 Requirements

| Requirement | Version |
|---|---|
| Python | 3.10+ |
| OS | Windows 10/11 |
| pip packages | `customtkinter`, `Pillow`, `pycairo` |

### Manual Install (if not using the bat script)

```bash
pip install -r requirements.txt
python generate_avatars.py
python main.py
```

---

## ⚙️ Settings & Customization

Click the **⚙️** button when the pet appears to customize:

| Setting | Description |
|---|---|
| **Avatar** | Choose from 5 characters |
| **Size** | Slider from 120px to 280px |
| **Messages** | Customize entry, yes, and snooze messages |
| **Button Text** | Change button labels |
| **Reminder Timer** | Set interval in minutes (default: 45) |
| **Snooze Timer** | Set snooze duration in minutes (default: 5) |
| **Close Permanently** | Check this + Apply to stop all reminders |

Settings persist in `settings.json` (auto-created, git-ignored).

---

## 🗂️ Project Structure

```
water-buddy/
├── main.py              # App controller & state machine
├── ui.py                # Transparent desktop window & buttons
├── animations.py        # Frame-based animation engine
├── reminder.py          # Timer management
├── settings.py          # Settings dataclass & persistence
├── settings_window.py   # Settings UI (Toplevel window)
├── generate_avatars.py  # Cairo-based avatar asset generator
├── setup_and_run.bat    # One-click setup script
├── requirements.txt     # Python dependencies
└── assets/
    ├── water_drop/      # Original blue water drop
    ├── batman/          # Dark Knight avatar
    ├── ironman/         # Iron Man avatar
    ├── captain_america/ # Captain America avatar
    └── vecna/           # Vecna (Stranger Things) avatar
```

---

## 🛠️ Tech Stack

- **Tkinter** + **CustomTkinter** — Transparent always-on-top desktop overlay
- **Cairo (pycairo)** — Vector graphics rendering with gradients & anti-aliasing
- **Pillow** — Image loading and resizing with LANCZOS filtering
- **Python dataclasses** — Clean settings management with JSON persistence

---

## 🧪 Debug Mode

For development/testing with shorter timers:

```bash
set DEBUG=1
python main.py
```

Debug mode: **1 min** reminder, **15 sec** snooze.

---

## 🤝 Contributing

This is a personal project, but feel free to fork and make it your own!

Ideas for contribution:
- Add more avatar characters
- Add sound effects
- Add daily water intake tracking
- Cross-platform support (macOS/Linux)

---

<p align="center">
  <strong>Stay hydrated! 💧</strong><br>
  <sub>Made with ❤️ by <a href="https://github.com/EchoVijay">Vijay</a></sub>
</p>
