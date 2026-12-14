"""Build assets/terminal-about.gif: a typing terminal (left) and Kirokaze's pixel-art desk scene (right).

Needs Pillow. Run: python3 scripts/make_terminal_gif.py
"""
import math
import random
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets" / "terminal-about.gif"

W, H = 960, 400
BG, PANEL, LINE, LINE2 = "#09090b", "#18181b", "#27272a", "#3f3f46"
INK, DIM, FAINT = "#f4f4f5", "#a1a1aa", "#71717a"
SPEECH, LLM, VISION, GPU, BACK = "#58A6FF", "#22D3EE", "#A78BFA", "#FBBF24", "#FB7185"

FONT_DIRS = ["/usr/share/fonts/truetype/noto/"]


def font(name, size):
    for d in FONT_DIRS:
        p = Path(d) / name
        if p.exists():
            return ImageFont.truetype(str(p), size)
    raise SystemExit(f"font {name} not found")


MONO = font("NotoSansMono-Regular.ttf", 14)
MONO_B = font("NotoSansMono-Bold.ttf", 14)
LOG = font("NotoSansMono-Regular.ttf", 13)
SMALL = font("NotoSansMono-Regular.ttf", 12)
CW = MONO.getlength("M")

FRAME_MS = 70

# ---------------------------------------------------------------- terminal script
def prompt(cwd):
    return [("→ ", SPEECH), (f"{cwd} ", LLM)]


# A neofetch-style self-introduction. Keep every line true: it is the first thing read about me.
script = [
    ("cmd", "neofetch", "~"),
    ("out", [("anhtu", SPEECH), ("@", DIM), ("haui", LLM)]),
    ("out", [("----------", FAINT)]),
    ("out", [("Name:      ", SPEECH), ("Trần Anh Tú", INK)]),
    ("out", [("Study:     ", SPEECH), ("Computer Science @ HaUI · year 3", INK)]),
    ("out", [("GPA:       ", SPEECH), ("3.54 / 4.0", INK)]),
    ("out", [("Lab:       ", SPEECH), ("OptivisionLab, HaUI", INK)]),
    ("out", [("Seeking:   ", SPEECH), ("AI Engineer intern · part-time · Hanoi", INK)]),
    ("out", [("Strongest: ", SPEECH), ("speaker diarization + ASR", INK)]),
    ("out", [("Building:  ", SPEECH), ("MeetingMindAI", INK)]),
    ("out", [("Exploring: ", SPEECH), ("speech · LLMs & RAG · computer vision", INK)]),
    ("out", [("Prefers:   ", SPEECH), ("shipping products over papers", INK)]),
    ("bar",),
    ("end", "~"),
]

# Expand into a timeline of (frame, kind, payload, cwd)
events, f = [], 6
for item in script:
    if item[0] == "cmd":
        events.append((f, "cmd", item[1], item[2]))
        f += 4 + math.ceil(len(item[1]) / 2) + 4  # pause, type 2 chars/frame, pause
    elif item[0] in ("out", "log", "bar"):
        events.append((f, item[0], item[1] if len(item) > 1 else None, None))
        f += 2
    else:
        events.append((f, "end", None, item[1]))
TYPING_END = f

# ---------------------------------------------------------------- right panel: Kirokaze pixel art
# Pixel art by Kirokaze (signature kept visible in the corner). Downloaded at build time, not stored in the repo.
ART_URL = "https://i.pinimg.com/originals/42/b4/22/42b4229a9ec3145edaa895b2415dd720.gif"
ART_CACHE = Path("/tmp") / "kirokaze-desk.gif"
if not ART_CACHE.exists():
    urllib.request.urlretrieve(ART_URL, ART_CACHE)
PX0, PY0, PX1, PY1 = 536, 60, 940, 330
_art = Image.open(ART_CACHE)
ART_MS = _art.info.get("duration", 30) or 30
AW = PX1 - PX0 - 4
AH = round(AW * _art.height / _art.width)
ART = []
for k in range(_art.n_frames):
    _art.seek(k)
    ART.append(_art.convert("RGB").resize((AW, AH), Image.LANCZOS))
MASK = Image.new("L", (AW, AH), 0)
ImageDraw.Draw(MASK).rounded_rectangle((0, 0, AW - 1, AH - 1), 12, fill=255)
# loop length: a whole number of art loops, long enough for the typing to finish and be read
ART_LOOP_MS = len(ART) * ART_MS
TOTAL = math.ceil((TYPING_END * FRAME_MS + 4000) / ART_LOOP_MS) * ART_LOOP_MS // FRAME_MS


def rr(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def draw_text_runs(d, x, y, runs, fnt=MONO):
    for s, c in runs:
        d.text((x, y), s, font=fnt, fill=c)
        x += fnt.getlength(s)
    return x


def frame(n):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # card + title bar
    rr(d, (0, 0, W - 1, H - 1), 18, fill=BG, outline=LINE)
    d.rounded_rectangle((1, 1, W - 2, 40), 17, fill=PANEL, corners=(True, True, False, False))
    d.line((1, 40, W - 2, 40), fill=LINE)
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        d.ellipse((18 + i * 20, 14, 30 + i * 20, 26), fill=c)
    title = "anhtu@haui: ~ - zsh"
    d.text(((W - SMALL.getlength(title)) / 2, 13), title, font=SMALL, fill=FAINT)
    d.text((W - 24 - SMALL.getlength("utf-8"), 13), "utf-8", font=SMALL, fill=FAINT)
    d.line((520, 52, 520, H - 14), fill=LINE)

    # ---- left: terminal
    x0, y, lh = 24, 54, 21
    for ev_f, kind, payload, cwd in events:
        if ev_f > n:
            break
        if kind == "cmd":
            if y > 56:
                y += 8  # breathing room before a new command
            x = draw_text_runs(d, x0, y, prompt(cwd), MONO_B)
            typed = min(len(payload), max(0, (n - ev_f - 4) * 2))
            d.text((x, y), payload[:typed], font=MONO, fill=INK)
            if typed < len(payload):
                cx = x + MONO.getlength(payload[:typed])
                d.rectangle((cx + 1, y + 2, cx + CW, y + 17), fill=SPEECH)
        elif kind == "out":
            draw_text_runs(d, x0, y, payload)
        elif kind == "log":
            draw_text_runs(d, x0, y + 3, payload, LOG)
        elif kind == "bar":  # neofetch colour blocks, in the README palette
            y += 6
            for i, c in enumerate([SPEECH, LLM, VISION, GPU, BACK, "#34D399", DIM, INK]):
                d.rectangle((x0 + i * 26, y + 2, x0 + i * 26 + 22, y + 16), fill=c)
        else:
            y += 8
            x = draw_text_runs(d, x0, y, prompt(cwd), MONO_B)
            if (n // 7) % 2 == 0:
                d.rectangle((x + 1, y + 2, x + CW, y + 17), fill=SPEECH)
        y += lh

    # ---- right: pixel art, frame picked by elapsed time so it plays at its own speed
    ox, oy = PX0 + 2, 52 + (H - 52 - (AH + 40)) // 2  # art + pill centred in the body
    py = oy + AH + 12
    im.paste(ART[(n * FRAME_MS // ART_MS) % len(ART)], (ox, oy), MASK)
    rr(d, (ox - 1, oy - 1, ox + AW, oy + AH), 13, outline="#1f6feb")

    # status pill under the panel
    pill = [("1 AM", VISION), ("rap", LLM), ("americano", GPU)]  # when, what is playing, what is in the cup
    pw = sum(SMALL.getlength(s) for s, _ in pill) + 22 * len(pill) + 14
    px = (PX0 + PX1 - pw) / 2
    rr(d, (px, py, px + pw, py + 26), 13, fill=PANEL, outline=LINE2)
    x = px + 14
    for s, c in pill:
        d.ellipse((x, py + 10, x + 6, py + 16), fill=c)
        d.text((x + 12, py + 6), s, font=SMALL, fill=DIM)
        x += SMALL.getlength(s) + 22
    return im


frames = [frame(n) for n in range(TOTAL)]
# one shared palette so colours don't shimmer between frames
# palette built from the terminal plus a spread of art frames, so both keep their colours
sheet = Image.new("RGB", (W, H * 4))
for i, k in enumerate((len(frames) - 1, len(frames) // 4, len(frames) // 2, 3 * len(frames) // 4)):
    sheet.paste(frames[k], (0, i * H))
pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
q = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
q[0].save(OUT, save_all=True, append_images=q[1:], duration=FRAME_MS, loop=0, optimize=True, disposal=1)
frames[-1].save(OUT.with_suffix(".last.png"))
print(OUT, len(frames), "frames", OUT.stat().st_size // 1024, "KB")
