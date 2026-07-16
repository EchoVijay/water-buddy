# generate_avatars.py
"""Generate full-body character avatars with legs using Cairo vector graphics.
Cute chibi proportions (big head, small body+legs), smooth gradients, anti-aliased.
8-frame walk cycles with leg stride, 3-frame idle blink. Personal use only."""

import cairo
import math
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent / "assets"
SIZE = 280  # Render at higher res, app downscales via settings
CX = SIZE / 2
CY = SIZE / 2


def new_surface():
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, SIZE, SIZE)
    ctx = cairo.Context(surface)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    return surface, ctx


def save_png(surface, path):
    surface.write_to_png(str(path))


def linear_grad(ctx, x0, y0, x1, y1, stops):
    pat = cairo.LinearGradient(x0, y0, x1, y1)
    for s in stops:
        pat.add_color_stop_rgba(*s)
    ctx.set_source(pat)


def radial_grad(ctx, cx, cy, r, stops):
    pat = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
    for s in stops:
        pat.add_color_stop_rgba(*s)
    ctx.set_source(pat)


def glow(ctx, cx, cy, r, red, green, blue):
    radial_grad(ctx, cx, cy, r, [
        (0.0, red, green, blue, 0.9),
        (0.6, red, green, blue, 0.4),
        (1.0, red, green, blue, 0.0),
    ])
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.fill()


def drop_shadow(ctx, cx, y, width):
    """Subtle ground shadow."""
    radial_grad(ctx, cx, y, width, [
        (0.0, 0, 0, 0, 0.3),
        (0.7, 0, 0, 0, 0.1),
        (1.0, 0, 0, 0, 0.0),
    ])
    ctx.save()
    ctx.translate(cx, y)
    ctx.scale(1, 0.3)
    ctx.arc(0, 0, width, 0, 2 * math.pi)
    ctx.restore()
    ctx.fill()


def sparkles(ctx):
    ctx.set_line_width(2.5)
    for px, py in [(30, 35), (248, 30), (25, 230), (252, 225)]:
        ctx.set_source_rgba(1.0, 0.85, 0.0, 0.9)
        ctx.move_to(px - 8, py); ctx.line_to(px + 8, py); ctx.stroke()
        ctx.move_to(px, py - 8); ctx.line_to(px, py + 8); ctx.stroke()


def anger_marks(ctx):
    ctx.set_line_width(3.5)
    ctx.set_source_rgba(0.9, 0.12, 0.08, 1)
    for px, py in [(220, 28), (50, 32)]:
        ctx.move_to(px, py); ctx.line_to(px + 11, py + 5); ctx.stroke()
        ctx.move_to(px + 11, py + 5); ctx.line_to(px + 6, py + 13); ctx.stroke()
        ctx.move_to(px + 11, py + 5); ctx.line_to(px + 17, py + 11); ctx.stroke()


def draw_legs(ctx, cx, y_start, leg_color, boot_color, phase, style="normal"):
    """Draw walking legs. phase 0-7 controls stride position."""
    stride = math.sin(phase * math.pi / 4) * 12
    # Left leg
    lx = cx - 12
    rx = cx + 12
    left_offset = stride
    right_offset = -stride

    for leg_x, offset in [(lx, left_offset), (rx, right_offset)]:
        ctx.set_source_rgba(*leg_color)
        # Thigh
        ctx.move_to(leg_x - 7, y_start)
        ctx.line_to(leg_x - 6 + offset * 0.3, y_start + 28)
        ctx.line_to(leg_x + 6 + offset * 0.3, y_start + 28)
        ctx.line_to(leg_x + 7, y_start)
        ctx.close_path()
        ctx.fill()
        # Shin
        ctx.move_to(leg_x - 6 + offset * 0.3, y_start + 28)
        ctx.line_to(leg_x - 5 + offset * 0.6, y_start + 52)
        ctx.line_to(leg_x + 5 + offset * 0.6, y_start + 52)
        ctx.line_to(leg_x + 6 + offset * 0.3, y_start + 28)
        ctx.close_path()
        ctx.fill()
        # Boot
        ctx.set_source_rgba(*boot_color)
        ctx.move_to(leg_x - 6 + offset * 0.6, y_start + 48)
        ctx.line_to(leg_x - 8 + offset * 0.7, y_start + 60)
        ctx.line_to(leg_x + 10 + offset * 0.7, y_start + 60)
        ctx.line_to(leg_x + 6 + offset * 0.6, y_start + 48)
        ctx.close_path()
        ctx.fill()


# ============================================================
# BATMAN
# ============================================================
def generate_batman():
    folder = ASSETS_DIR / "batman"
    folder.mkdir(parents=True, exist_ok=True)

    def draw_batman(ctx, phase=0, blink=0, mood="normal"):
        sway = math.sin(phase * math.pi / 4) * 2.5

        # Ground shadow
        drop_shadow(ctx, CX, 268, 40)

        # Cape (flows behind, above legs)
        ctx.save()
        ctx.translate(sway * 0.3, 0)
        linear_grad(ctx, CX - 50, 100, CX + 50, 270, [
            (0.0, 0.04, 0.04, 0.06, 1),
            (1.0, 0.02, 0.02, 0.04, 0.9),
        ])
        cape_sway = sway * 1.5
        ctx.move_to(CX - 28, 108)
        ctx.curve_to(CX - 55, 140, CX - 65 - cape_sway, 200, CX - 55 - cape_sway, 260)
        ctx.line_to(CX + 55 + cape_sway, 260)
        ctx.curve_to(CX + 65 + cape_sway, 200, CX + 55, 140, CX + 28, 108)
        ctx.close_path()
        ctx.fill()
        ctx.restore()

        # Legs
        draw_legs(ctx, CX + sway, 198, (0.18, 0.18, 0.20, 1), (0.1, 0.1, 0.12, 1), phase)

        # Body/torso (dark gray armor)
        linear_grad(ctx, CX, 110, CX, 205, [
            (0.0, 0.28, 0.28, 0.32, 1),
            (0.7, 0.2, 0.2, 0.23, 1),
            (1.0, 0.16, 0.16, 0.18, 1),
        ])
        ctx.move_to(CX - 38 + sway, 112)
        ctx.curve_to(CX - 48, 130, CX - 45, 170, CX - 30, 200)
        ctx.line_to(CX + 30, 200)
        ctx.curve_to(CX + 45, 170, CX + 48, 130, CX + 38 + sway, 112)
        ctx.close_path()
        ctx.fill()

        # Belt
        ctx.set_source_rgba(0.9, 0.78, 0.2, 1)
        ctx.rectangle(CX - 28 + sway, 185, 56, 10)
        ctx.fill()
        ctx.set_source_rgba(0.75, 0.65, 0.15, 1)
        for bx in range(-20, 21, 10):
            ctx.rectangle(CX + bx + sway - 3, 186, 6, 8)
            ctx.stroke()

        # Bat symbol on chest
        ctx.set_source_rgba(0.02, 0.02, 0.03, 1)
        bat_y = 152
        ctx.save()
        ctx.translate(CX + sway, bat_y)
        ctx.scale(1.2, 1)
        ctx.move_to(0, -5)
        ctx.curve_to(-8, -10, -18, -6, -14, 0)
        ctx.curve_to(-10, -3, -5, 2, 0, 5)
        ctx.curve_to(5, 2, 10, -3, 14, 0)
        ctx.curve_to(18, -6, 8, -10, 0, -5)
        ctx.close_path()
        ctx.fill()
        ctx.restore()

        # Head (cute big proportions)
        ctx.save()
        ctx.translate(sway, 0)
        # Cowl
        linear_grad(ctx, CX, 10, CX, 110, [
            (0.0, 0.06, 0.06, 0.08, 1),
            (1.0, 0.04, 0.04, 0.06, 1),
        ])
        ctx.move_to(CX, 112)
        ctx.curve_to(CX - 22, 110, CX - 38, 98, CX - 42, 78)
        ctx.curve_to(CX - 44, 58, CX - 40, 38, CX - 32, 25)
        ctx.line_to(CX - 20, 10)
        ctx.line_to(CX - 14, -8)  # left ear
        ctx.line_to(CX - 10, 15)
        ctx.curve_to(CX - 4, 12, CX + 4, 12, CX + 10, 15)
        ctx.line_to(CX + 14, -8)  # right ear
        ctx.line_to(CX + 20, 10)
        ctx.curve_to(CX + 32, 25, CX + 40, 38, CX + 44, 58)
        ctx.curve_to(CX + 42, 78, CX + 38, 98, CX + 22, 110)
        ctx.close_path()
        ctx.fill()

        # Face (skin)
        linear_grad(ctx, CX, 68, CX, 112, [
            (0.0, 0.9, 0.8, 0.74, 1),
            (1.0, 0.84, 0.74, 0.68, 1),
        ])
        ctx.move_to(CX - 25, 72)
        ctx.curve_to(CX - 28, 85, CX - 24, 100, CX - 14, 107)
        ctx.curve_to(CX - 5, 112, CX + 5, 112, CX + 14, 107)
        ctx.curve_to(CX + 24, 100, CX + 28, 85, CX + 25, 72)
        ctx.close_path()
        ctx.fill()

        # Eyes
        eye_h = 3 if blink == 2 else (6 if blink == 1 else 10)
        for ex in [-15, 15]:
            glow(ctx, CX + ex, 78, 12, 0.9, 0.95, 1.0)
            ctx.set_source_rgba(0.95, 0.97, 1.0, 1)
            ctx.save()
            ctx.translate(CX + ex, 78)
            ctx.scale(10, eye_h)
            ctx.arc(0, 0, 1, 0, 2 * math.pi)
            ctx.restore()
            ctx.fill()

        # Mouth
        ctx.set_source_rgba(0.5, 0.38, 0.35, 1)
        ctx.set_line_width(1.5)
        ctx.move_to(CX - 8, 100)
        ctx.curve_to(CX - 3, 102, CX + 3, 102, CX + 8, 100)
        ctx.stroke()

        if mood == "angry":
            ctx.set_source_rgba(0.06, 0.06, 0.08, 1)
            ctx.set_line_width(2.5)
            ctx.move_to(CX - 26, 68); ctx.line_to(CX - 8, 72); ctx.stroke()
            ctx.move_to(CX + 26, 68); ctx.line_to(CX + 8, 72); ctx.stroke()

        ctx.restore()

    # Generate frames
    for blink in range(3):
        s, c = new_surface(); draw_batman(c, blink=blink); save_png(s, folder / f"idle{blink+1}.png")
    s, c = new_surface(); draw_batman(c); save_png(s, folder / "idle.png")
    s, c = new_surface(); draw_batman(c, mood="happy"); sparkles(c); save_png(s, folder / "happy.png")
    s, c = new_surface(); draw_batman(c, mood="angry"); anger_marks(c); save_png(s, folder / "angry.png")
    for i in range(8):
        s, c = new_surface(); draw_batman(c, phase=i); save_png(s, folder / f"walk_in{i+1}.png")
    for i in range(8):
        s, c = new_surface(); draw_batman(c, phase=7 - i); save_png(s, folder / f"walk_out{i+1}.png")
    print("  ✓ Batman")


# ============================================================
# IRON MAN
# ============================================================
def generate_ironman():
    folder = ASSETS_DIR / "ironman"
    folder.mkdir(parents=True, exist_ok=True)

    def draw_ironman(ctx, phase=0, visor="normal"):
        sway = math.sin(phase * math.pi / 4) * 2.5
        drop_shadow(ctx, CX, 268, 38)

        # Legs (red with gold knees)
        draw_legs(ctx, CX + sway, 198, (0.6, 0.1, 0.08, 1), (0.8, 0.65, 0.2, 1), phase)

        # Torso armor
        linear_grad(ctx, CX - 40, 110, CX + 40, 205, [
            (0.0, 0.65, 0.1, 0.08, 1),
            (0.4, 0.72, 0.12, 0.1, 1),
            (1.0, 0.55, 0.08, 0.06, 1),
        ])
        ctx.move_to(CX - 40 + sway, 112)
        ctx.curve_to(CX - 50, 135, CX - 45, 175, CX - 28, 200)
        ctx.line_to(CX + 28, 200)
        ctx.curve_to(CX + 45, 175, CX + 50, 135, CX + 40 + sway, 112)
        ctx.close_path()
        ctx.fill()

        # Gold ab section
        linear_grad(ctx, CX, 165, CX, 198, [
            (0.0, 0.85, 0.7, 0.22, 1),
            (1.0, 0.7, 0.55, 0.15, 1),
        ])
        ctx.rectangle(CX - 20 + sway, 168, 40, 30)
        ctx.fill()

        # Arc reactor
        glow(ctx, CX + sway, 150, 20, 0.3, 0.7, 1.0)
        radial_grad(ctx, CX + sway, 150, 10, [
            (0.0, 0.95, 0.98, 1.0, 1),
            (0.5, 0.4, 0.75, 1.0, 1),
            (1.0, 0.2, 0.5, 0.8, 1),
        ])
        ctx.arc(CX + sway, 150, 10, 0, 2 * math.pi)
        ctx.fill()

        # Gold shoulders
        for side in [-1, 1]:
            linear_grad(ctx, CX + side * 35, 108, CX + side * 60, 145, [
                (0.0, 0.88, 0.73, 0.25, 1),
                (1.0, 0.7, 0.55, 0.15, 1),
            ])
            ctx.move_to(CX + side * 32 + sway, 112)
            ctx.curve_to(CX + side * 50, 115, CX + side * 55, 130, CX + side * 48, 148)
            ctx.curve_to(CX + side * 42, 140, CX + side * 36, 125, CX + side * 32, 115)
            ctx.close_path()
            ctx.fill()

        # Head/helmet (big cute proportion)
        ctx.save()
        ctx.translate(sway, 0)

        # Red top
        linear_grad(ctx, CX, 8, CX, 65, [
            (0.0, 0.62, 0.1, 0.08, 1),
            (0.5, 0.72, 0.14, 0.1, 1),
            (1.0, 0.58, 0.1, 0.08, 1),
        ])
        ctx.move_to(CX - 36, 65)
        ctx.curve_to(CX - 38, 40, CX - 28, 18, CX - 15, 10)
        ctx.curve_to(CX - 5, 5, CX + 5, 5, CX + 15, 10)
        ctx.curve_to(CX + 28, 18, CX + 38, 40, CX + 36, 65)
        ctx.close_path()
        ctx.fill()

        # Gold faceplate
        linear_grad(ctx, CX - 34, 60, CX + 34, 110, [
            (0.0, 0.9, 0.76, 0.28, 1),
            (0.4, 0.86, 0.72, 0.25, 1),
            (1.0, 0.68, 0.54, 0.18, 1),
        ])
        ctx.move_to(CX - 36, 65)
        ctx.curve_to(CX - 37, 82, CX - 32, 96, CX - 22, 105)
        ctx.curve_to(CX - 12, 112, CX + 12, 112, CX + 22, 105)
        ctx.curve_to(CX + 32, 96, CX + 37, 82, CX + 36, 65)
        ctx.close_path()
        ctx.fill()

        # Visor eyes
        vr, vg, vb = (0.6, 0.92, 1.0) if visor == "normal" else \
            (0.4, 1.0, 0.5) if visor == "happy" else (1.0, 0.25, 0.2)
        for side in [-1, 1]:
            glow(ctx, CX + side * 14, 72, 10, vr, vg, vb)
            ctx.set_source_rgba(vr, vg, vb, 1)
            ctx.move_to(CX + side * 6, 70)
            ctx.line_to(CX + side * 24, 67)
            ctx.line_to(CX + side * 22, 76)
            ctx.line_to(CX + side * 7, 77)
            ctx.close_path()
            ctx.fill()

        # Mouth grill
        ctx.set_source_rgba(0.6, 0.48, 0.16, 1)
        ctx.rectangle(CX - 12, 92, 24, 10)
        ctx.fill()
        ctx.set_source_rgba(0.45, 0.35, 0.1, 1)
        ctx.set_line_width(1)
        for mx in range(-10, 11, 3):
            ctx.move_to(CX + mx, 92); ctx.line_to(CX + mx, 102); ctx.stroke()

        # Center line
        ctx.set_source_rgba(0.55, 0.42, 0.12, 0.4)
        ctx.set_line_width(1)
        ctx.move_to(CX, 50); ctx.line_to(CX, 110); ctx.stroke()

        ctx.restore()

    for i in range(3):
        s, c = new_surface(); draw_ironman(c); save_png(s, folder / f"idle{i+1}.png")
    s, c = new_surface(); draw_ironman(c); save_png(s, folder / "idle.png")
    s, c = new_surface(); draw_ironman(c, visor="happy"); sparkles(c); save_png(s, folder / "happy.png")
    s, c = new_surface(); draw_ironman(c, visor="angry"); anger_marks(c); save_png(s, folder / "angry.png")
    for i in range(8):
        s, c = new_surface(); draw_ironman(c, phase=i); save_png(s, folder / f"walk_in{i+1}.png")
    for i in range(8):
        s, c = new_surface(); draw_ironman(c, phase=7 - i); save_png(s, folder / f"walk_out{i+1}.png")
    print("  ✓ Iron Man")


# ============================================================
# CAPTAIN AMERICA
# ============================================================
def generate_captain_america():
    folder = ASSETS_DIR / "captain_america"
    folder.mkdir(parents=True, exist_ok=True)

    def draw_cap(ctx, phase=0, blink=0, mood="normal"):
        sway = math.sin(phase * math.pi / 4) * 2.5
        drop_shadow(ctx, CX, 268, 38)

        # Legs (blue pants, red boots)
        draw_legs(ctx, CX + sway, 198, (0.12, 0.22, 0.52, 1), (0.7, 0.15, 0.12, 1), phase)

        # Torso
        linear_grad(ctx, CX, 110, CX, 202, [
            (0.0, 0.15, 0.28, 0.62, 1),
            (1.0, 0.1, 0.22, 0.52, 1),
        ])
        ctx.move_to(CX - 38 + sway, 112)
        ctx.curve_to(CX - 48, 135, CX - 42, 175, CX - 26, 200)
        ctx.line_to(CX + 26, 200)
        ctx.curve_to(CX + 42, 175, CX + 48, 135, CX + 38 + sway, 112)
        ctx.close_path()
        ctx.fill()

        # Stripes
        for i, (r, g, b) in enumerate([(0.75, 0.14, 0.12), (0.94, 0.94, 0.96), (0.75, 0.14, 0.12)]):
            ctx.set_source_rgba(r, g, b, 1)
            ctx.rectangle(CX - 22 + sway, 165 + i * 11, 44, 9)
            ctx.fill()

        # Star
        ctx.set_source_rgba(0.96, 0.96, 1.0, 1)
        star_y = 148
        ctx.move_to(CX + sway, star_y - 10)
        for i in range(1, 10):
            angle = math.radians(-90 + i * 36)
            r = 10 if i % 2 == 0 else 5
            ctx.line_to(CX + sway + r * math.cos(angle), star_y + r * math.sin(angle))
        ctx.close_path()
        ctx.fill()

        # Neck
        ctx.set_source_rgba(0.86, 0.75, 0.67, 1)
        ctx.rectangle(CX - 11 + sway, 98, 22, 18)
        ctx.fill()

        # Head/helmet
        ctx.save()
        ctx.translate(sway, 0)
        linear_grad(ctx, CX, 5, CX, 70, [
            (0.0, 0.15, 0.3, 0.65, 1),
            (1.0, 0.12, 0.25, 0.55, 1),
        ])
        ctx.move_to(CX - 38, 95)
        ctx.curve_to(CX - 40, 65, CX - 36, 35, CX - 22, 18)
        ctx.curve_to(CX - 10, 6, CX + 10, 6, CX + 22, 18)
        ctx.curve_to(CX + 36, 35, CX + 40, 65, CX + 38, 95)
        ctx.close_path()
        ctx.fill()

        # "A" on forehead
        ctx.set_source_rgba(0.95, 0.95, 1.0, 1)
        ctx.set_line_width(3.5)
        ctx.move_to(CX, 14); ctx.line_to(CX - 8, 38); ctx.stroke()
        ctx.move_to(CX, 14); ctx.line_to(CX + 8, 38); ctx.stroke()
        ctx.set_line_width(2.5)
        ctx.move_to(CX - 5, 30); ctx.line_to(CX + 5, 30); ctx.stroke()

        # Wings
        ctx.set_source_rgba(0.95, 0.95, 1.0, 0.9)
        for side in [-1, 1]:
            ctx.move_to(CX + side * 32, 42)
            ctx.line_to(CX + side * 48, 32)
            ctx.line_to(CX + side * 42, 46)
            ctx.close_path()
            ctx.fill()

        # Face
        linear_grad(ctx, CX, 52, CX, 98, [
            (0.0, 0.9, 0.79, 0.72, 1),
            (1.0, 0.83, 0.72, 0.65, 1),
        ])
        ctx.move_to(CX - 24, 55)
        ctx.curve_to(CX - 26, 70, CX - 22, 88, CX - 12, 94)
        ctx.curve_to(CX - 4, 98, CX + 4, 98, CX + 12, 94)
        ctx.curve_to(CX + 22, 88, CX + 26, 70, CX + 24, 55)
        ctx.close_path()
        ctx.fill()

        # Eyes
        eye_h = 2.5 if blink == 2 else (4.5 if blink == 1 else 7)
        for side in [-1, 1]:
            ctx.set_source_rgba(0.2, 0.4, 0.72, 1)
            ctx.save()
            ctx.translate(CX + side * 10, 72)
            ctx.scale(6, eye_h)
            ctx.arc(0, 0, 1, 0, 2 * math.pi)
            ctx.restore()
            ctx.fill()
            if blink == 0:
                ctx.set_source_rgba(0, 0, 0, 1)
                ctx.arc(CX + side * 10, 72, 2.5, 0, 2 * math.pi)
                ctx.fill()
                ctx.set_source_rgba(1, 1, 1, 0.7)
                ctx.arc(CX + side * 10 + 1.5, 70, 1.2, 0, 2 * math.pi)
                ctx.fill()

        # Mouth
        ctx.set_source_rgba(0.58, 0.36, 0.32, 1)
        ctx.set_line_width(1.5)
        if mood == "happy":
            ctx.arc(CX, 88, 6, 0.1, math.pi - 0.1); ctx.stroke()
        else:
            ctx.move_to(CX - 6, 88); ctx.line_to(CX + 6, 88); ctx.stroke()

        ctx.restore()

    for blink in range(3):
        s, c = new_surface(); draw_cap(c, blink=blink); save_png(s, folder / f"idle{blink+1}.png")
    s, c = new_surface(); draw_cap(c); save_png(s, folder / "idle.png")
    s, c = new_surface(); draw_cap(c, mood="happy"); sparkles(c); save_png(s, folder / "happy.png")
    s, c = new_surface(); draw_cap(c, mood="angry"); anger_marks(c); save_png(s, folder / "angry.png")
    for i in range(8):
        s, c = new_surface(); draw_cap(c, phase=i); save_png(s, folder / f"walk_in{i+1}.png")
    for i in range(8):
        s, c = new_surface(); draw_cap(c, phase=7 - i); save_png(s, folder / f"walk_out{i+1}.png")
    print("  ✓ Captain America")


# ============================================================
# VECNA
# ============================================================
def generate_vecna():
    folder = ASSETS_DIR / "vecna"
    folder.mkdir(parents=True, exist_ok=True)

    def draw_vecna(ctx, phase=0, mood="normal"):
        sway = math.sin(phase * math.pi / 4) * 2
        drop_shadow(ctx, CX, 268, 35)

        # Vines (behind everything)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        vines = [(-30, 70, -60, 20, -75, -15), (30, 70, 60, 20, 75, -15),
                 (-45, 130, -78, 105, -88, 80), (45, 130, 78, 105, 88, 80),
                 (-20, 35, -45, 5, -40, -25), (22, 30, 48, 2, 44, -22)]
        for x1, y1, x2, y2, x3, y3 in vines:
            vs = sway * (1 + abs(x1) / 50)
            ctx.set_line_width(4.5)
            ctx.set_source_rgba(0.16, 0.26, 0.1, 0.9)
            ctx.move_to(CX + x1, y1)
            ctx.curve_to(CX + x1 + vs, y1 - 12, CX + x2 + vs, y2 + 8, CX + x3 + vs * 1.4, y3)
            ctx.stroke()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.1, 0.2, 0.06, 0.8)
            ctx.move_to(CX + x3 + vs * 1.4, y3)
            ctx.line_to(CX + x3 + vs * 1.6 + 6, y3 - 10)
            ctx.stroke()

        # Legs (skeletal, thin)
        draw_legs(ctx, CX + sway, 198, (0.2, 0.12, 0.1, 1), (0.15, 0.08, 0.06, 1), phase, "thin")

        # Torso (decayed)
        linear_grad(ctx, CX, 108, CX, 202, [
            (0.0, 0.24, 0.14, 0.11, 1),
            (1.0, 0.16, 0.09, 0.07, 1),
        ])
        ctx.move_to(CX - 34 + sway, 110)
        ctx.curve_to(CX - 42, 130, CX - 38, 172, CX - 24, 200)
        ctx.line_to(CX + 24, 200)
        ctx.curve_to(CX + 38, 172, CX + 42, 130, CX + 34 + sway, 110)
        ctx.close_path()
        ctx.fill()

        # Exposed ribs
        ctx.set_source_rgba(0.35, 0.12, 0.08, 0.6)
        ctx.set_line_width(2)
        for ry in range(140, 185, 12):
            ctx.move_to(CX - 18 + sway, ry)
            ctx.curve_to(CX - 8, ry - 3, CX + 8, ry - 3, CX + 18, ry)
            ctx.stroke()

        # Head (elongated skull)
        ctx.save()
        ctx.translate(sway, 0)
        linear_grad(ctx, CX, 5, CX, 110, [
            (0.0, 0.25, 0.16, 0.12, 1),
            (0.5, 0.22, 0.13, 0.1, 1),
            (1.0, 0.18, 0.1, 0.08, 1),
        ])
        ctx.move_to(CX, 110)
        ctx.curve_to(CX - 16, 108, CX - 30, 95, CX - 35, 72)
        ctx.curve_to(CX - 38, 48, CX - 34, 28, CX - 22, 14)
        ctx.curve_to(CX - 10, 4, CX + 10, 4, CX + 22, 14)
        ctx.curve_to(CX + 34, 28, CX + 38, 48, CX + 35, 72)
        ctx.curve_to(CX + 30, 95, CX + 16, 108, CX, 110)
        ctx.close_path()
        ctx.fill()

        # Cracks
        ctx.set_line_width(1.6)
        cracks = [
            [(CX - 18, 15), (CX - 24, 40), (CX - 20, 65), (CX - 16, 88)],
            [(CX + 14, 18), (CX + 22, 42), (CX + 18, 68)],
            [(CX - 6, 30), (CX - 10, 55), (CX - 7, 78)],
            [(CX + 5, 40), (CX + 9, 62), (CX + 7, 85)],
        ]
        for crack in cracks:
            ctx.set_source_rgba(0.5, 0.2, 0.14, 0.8)
            ctx.move_to(*crack[0])
            for pt in crack[1:]:
                ctx.line_to(*pt)
            ctx.stroke()

        # Nose
        ctx.set_source_rgba(0.12, 0.06, 0.05, 1)
        ctx.move_to(CX - 4, 72); ctx.curve_to(CX - 2, 80, CX + 2, 80, CX + 4, 72)
        ctx.fill()

        # Mouth with teeth
        ctx.set_source_rgba(0.04, 0.02, 0.02, 1)
        ctx.rectangle(CX - 14, 88, 28, 12)
        ctx.fill()
        ctx.set_source_rgba(0.82, 0.76, 0.66, 1)
        for tx in range(-11, 12, 4):
            ctx.rectangle(CX + tx, 88, 3, 7)
            ctx.fill()

        # Glowing eyes
        eye_r = 0.88 if mood != "angry" else 1.0
        eye_size = 12 if mood != "angry" else 16
        for side in [-1, 1]:
            glow(ctx, CX + side * 14, 55, eye_size, eye_r, 0.18, 0.08)
            radial_grad(ctx, CX + side * 14, 55, 7, [
                (0.0, 1.0, 0.5, 0.2, 1),
                (0.6, 0.9, 0.2, 0.1, 1),
                (1.0, 0.7, 0.1, 0.05, 0.9),
            ])
            ctx.arc(CX + side * 14, 55, 7, 0, 2 * math.pi)
            ctx.fill()

        ctx.restore()

    for i in range(3):
        s, c = new_surface(); draw_vecna(c); save_png(s, folder / f"idle{i+1}.png")
    s, c = new_surface(); draw_vecna(c); save_png(s, folder / "idle.png")
    s, c = new_surface(); draw_vecna(c, mood="happy"); sparkles(c); save_png(s, folder / "happy.png")
    s, c = new_surface(); draw_vecna(c, mood="angry"); anger_marks(c); save_png(s, folder / "angry.png")
    for i in range(8):
        s, c = new_surface(); draw_vecna(c, phase=i); save_png(s, folder / f"walk_in{i+1}.png")
    for i in range(8):
        s, c = new_surface(); draw_vecna(c, phase=7 - i); save_png(s, folder / f"walk_out{i+1}.png")
    print("  ✓ Vecna")


if __name__ == "__main__":
    print("Generating full-body avatars with legs (Cairo)...")
    generate_batman()
    generate_ironman()
    generate_captain_america()
    generate_vecna()
    print("\nDone! All avatars with legs, gradients, and smooth animations.")
