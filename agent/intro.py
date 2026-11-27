"""Dot-grid intro. Usage:
    python intro.py --text HELLO --out intro_en.mp4
    python intro.py --text HOLA  --out intro_es.mp4
"""
import argparse
from PIL import Image, ImageDraw
import imageio.v2 as imageio
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--text", default="HELLO", help="word to spell (letters in FONT below)")
ap.add_argument("--out", default="intro.mp4", help="output video file")
args = ap.parse_args()

W, H, FPS, SECONDS = 1920, 1080, 30, 10
frames = FPS * SECONDS
SS = 2                                   # draw at 2x, shrink down = smooth edges
BG, DIM, ORANGE = "#0E181B", (38, 56, 61), (255, 141, 96)
video = imageio.get_writer(args.out, fps=FPS, quality=8,
                           macro_block_size=1)   # keep 1080 exactly (no padding to 1088)

# --- the grid of dots ---------------------------------------------------------
STEP = 60
cols, rows = W // STEP, H // STEP        # 32 x 18 dots
grid = [((c + 0.5) * STEP, (r + 0.5) * STEP) for r in range(rows) for c in range(cols)]
rng = np.random.default_rng(7)
light_order = rng.permutation(len(grid))  # the order the dots light up in
light_time = np.empty(len(grid))
light_time[light_order] = np.linspace(0.15, 2.2, len(grid))  # seconds

# --- the word, in a 5x7 dot font ----------------------------------------------------
FONT = {
    "H": ["X...X", "X...X", "X...X", "XXXXX", "X...X", "X...X", "X...X"],
    "E": ["XXXXX", "X....", "X....", "XXXX.", "X....", "X....", "XXXXX"],
    "L": ["X....", "X....", "X....", "X....", "X....", "X....", "XXXXX"],
    "O": [".XXX.", "X...X", "X...X", "X...X", "X...X", "X...X", ".XXX."],
    "A": [".XXX.", "X...X", "X...X", "XXXXX", "X...X", "X...X", "X...X"],
}
word = args.text.upper()
missing = [ch for ch in word if ch not in FONT]
if missing:
    raise SystemExit(f"No dot-font letter for: {' '.join(missing)} (add it to FONT)")
DOT = 0.36                               # dot radius as a fraction of the letter grid cell
span = len(word) * 6 - 1                 # letter columns incl. 1-column gaps
CELL = 0.70 * W / (span - 1 + 2 * DOT)   # outer dot edges span 70% of the screen width
word_w = span * CELL
x0, y0 = (W - word_w) / 2 + CELL / 2, (H - 7 * CELL) / 2 + CELL / 2
targets = [(x0 + (i * 6 + c) * CELL, y0 + r * CELL)
           for i, ch in enumerate(word)
           for r, line in enumerate(FONT[ch])
           for c, px in enumerate(line) if px == "X"]

# random dots from all over the screen fly in to form the letters;
# pairing left-to-right keeps their paths from tangling
sources = sorted(rng.choice(len(grid), len(targets), replace=False), key=lambda g: grid[g][0])
movers = {g: t for g, t in zip(sources, sorted(targets))}   # grid index -> target
delay = {g: 0.6 * rng.random() for g in movers}             # small stagger (s)
draw_order = [g for g in range(len(grid)) if g not in movers] + list(movers)


def ease(t):                             # smooth start and stop, clamped to 0..1
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    return tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))


GATHER_START, GATHER_LEN = 2.5, 2.4      # letters done by ~5.5 s
SWEEP_START, SWEEP_LEN = 6.0, 1.5        # then a light sweeps across the word

for i in range(frames):
    s = i / FPS                          # time in seconds
    img = Image.new("RGB", (W * SS, H * SS), BG)
    draw = ImageDraw.Draw(img)
    move = ease((s - GATHER_START) / GATHER_LEN)
    sweep_x = -300 + (W + 600) * ((s - SWEEP_START) / SWEEP_LEN)
    for g in draw_order:                 # letter dots drawn last, so they stay on top
        gx, gy = grid[g]
        lit = ease((s - light_time[g]) / 0.25)   # quick fade from dim to orange
        x, y, r = gx, gy, 6 + 2 * lit
        if g in movers:
            tx, ty = movers[g]
            m = ease((s - GATHER_START - delay[g]) / GATHER_LEN)
            x, y = gx + (tx - gx) * m, gy + (ty - gy) * m
            r += (CELL * DOT - r) * m
            color = mix(DIM, ORANGE, lit)
            glow = max(0.0, 1 - abs(x - sweep_x) / 160)   # sweep brightens nearby dots
            color = mix(color, (255, 226, 205), 0.7 * glow)
            r += 3 * glow
        else:
            color = mix(mix(DIM, ORANGE, lit), (14, 24, 27), move)   # fade into background
            if move >= 1:
                continue
        # a freshly lit dot pops: briefly bigger and brighter, then settles
        age = s - light_time[g]
        flash = lit * max(0.0, 1 - age / 0.7) if age > 0 else 0
        color = mix(color, (255, 226, 205), 0.6 * flash * (1 - move))
        r += 5 * flash
        draw.ellipse(((x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS), fill=color)
    img = img.resize((W, H), Image.LANCZOS)
    video.append_data(np.array(img))

video.close()
