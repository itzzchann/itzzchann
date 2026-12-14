"""Build assets/terminal-about.gif: a 1 AM desktop. Kirokaze's pixel-art desk scene is the wallpaper,
a translucent terminal window floats over it running neofetch, and a menu bar carries my habits.

Needs Pillow. Run: python3 scripts/make_terminal_gif.py
"""
import math
from PIL import ImageFilter
import random
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets" / "terminal-about.gif"

W, H = 960, 540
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


MONO = font("NotoSansMono-Regular.ttf", 13)
MONO_B = font("NotoSansMono-Bold.ttf", 13)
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

# ---------------------------------------------------------------- wallpaper: Kirokaze pixel art
# Pixel art by Kirokaze (signature kept visible in the corner). Downloaded at build time, not stored in the repo.
ART_URL = "https://i.pinimg.com/originals/42/b4/22/42b4229a9ec3145edaa895b2415dd720.gif"
ART_CACHE = Path("/tmp") / "kirokaze-desk.gif"
if not ART_CACHE.exists():
    urllib.request.urlretrieve(ART_URL, ART_CACHE)
_art = Image.open(ART_CACHE)
ART_MS = _art.info.get("duration", 30) or 30
# Scale past "cover" and anchor bottom-left: the blinds and drawers sit under the terminal
# window, the person, desk and monitor land in the open right half, and the signature stays visible.
# Nearest-neighbour keeps the pixel art crisp.
scale = max(W / _art.width, H / _art.height) * 1.25
SW_, SH_ = math.ceil(_art.width * scale), math.ceil(_art.height * scale)
resample = Image.NEAREST
ART = []
for k in range(_art.n_frames):
    _art.seek(k)
    fr = _art.convert("RGB").resize((SW_, SH_), resample)
    ox, oy = 0, SH_ - H
    ART.append(fr.crop((ox, oy, ox + W, oy + H)))
ART_LOOP_MS = len(ART) * ART_MS
TOTAL = math.ceil((TYPING_END * FRAME_MS + 4000) / ART_LOOP_MS) * ART_LOOP_MS // FRAME_MS

# ---------------------------------------------------------------- layout
MENU_H = 30
WIN = (20, 58, 446, 436)            # floating terminal window: x0, y0, x1, y1
WIN_TITLE_H = 32
WIN_ALPHA = .88                      # how opaque the window glass is over the wallpaper
CARD_R = 18


def rounded_mask(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m


CARD_MASK = rounded_mask((W, H), CARD_R)
WIN_W, WIN_H_ = WIN[2] - WIN[0], WIN[3] - WIN[1]
WIN_MASK = rounded_mask((WIN_W, WIN_H_), 14)
SHADOW = Image.new("L", (W, H), 0)
ImageDraw.Draw(SHADOW).rounded_rectangle((WIN[0] + 4, WIN[1] + 14, WIN[2] + 4, WIN[3] + 18), 16, fill=170)
SHADOW = SHADOW.filter(ImageFilter.GaussianBlur(18))
BLACK = Image.new("RGB", (W, H), "#000000")


def rr(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def draw_text_runs(d, x, y, runs, fnt=MONO):
    for s, c in runs:
        d.text((x, y), s, font=fnt, fill=c)
        x += fnt.getlength(s)
    return x


def glass(im, box, alpha, colour, mask=None):
    """Lay a tinted, mostly opaque pane over part of the wallpaper."""
    region = im.crop(box)
    tinted = Image.blend(region, Image.new("RGB", region.size, colour), alpha)
    im.paste(tinted, box[:2], mask)


def frame(n):
    im = ART[(n * FRAME_MS // ART_MS) % len(ART)].copy()
    # window shadow, then the window glass
    im = Image.composite(BLACK, im, SHADOW)
    glass(im, WIN, WIN_ALPHA, BG, WIN_MASK)
    d = ImageDraw.Draw(im)

    # ---- menu bar: who is logged in on the left, the 1 AM status on the right
    glass(im, (0, 0, W, MENU_H), .72, BG)
    d = ImageDraw.Draw(im)
    d.line((0, MENU_H, W, MENU_H), fill=LINE)
    d.text((20, 7), "anhtu@haui", font=MONO_B, fill=INK)
    status = [("1:00 AM", VISION), ("rap", LLM), ("americano", GPU)]  # when, what is playing, what is in the cup
    x = W - 20 - sum(SMALL.getlength(s) + 26 for s, _ in status) + 8
    for s, c in status:
        d.ellipse((x, 12, x + 7, 19), fill=c)
        d.text((x + 13, 8), s, font=SMALL, fill=INK)
        x += SMALL.getlength(s) + 26

    # ---- terminal window chrome
    x0w, y0w, x1w, y1w = WIN
    rr(d, (x0w, y0w, x1w - 1, y1w - 1), 14, outline=LINE2)
    d.line((x0w + 1, y0w + WIN_TITLE_H, x1w - 2, y0w + WIN_TITLE_H), fill=LINE)
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        d.ellipse((x0w + 14 + i * 18, y0w + 11, x0w + 25 + i * 18, y0w + 22), fill=c)
    title = "~ - zsh"
    d.text(((x0w + x1w - SMALL.getlength(title)) / 2, y0w + 9), title, font=SMALL, fill=FAINT)

    # ---- terminal text
    x0, y, lh = x0w + 18, y0w + WIN_TITLE_H + 12, 21
    top = y
    for ev_f, kind, payload, cwd in events:
        if ev_f > n:
            break
        if kind == "cmd":
            if y > top:
                y += 8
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

    # rounded outer card, like the other README panels
    card = Image.new("RGB", (W, H), BG)
    card.paste(im, (0, 0), CARD_MASK)
    ImageDraw.Draw(card).rounded_rectangle((0, 0, W - 1, H - 1), CARD_R, outline=LINE)
    return card


frames = [frame(n) for n in range(TOTAL)]
# one shared palette so colours don't shimmer between frames
# palette built from the terminal plus a spread of art frames, so both keep their colours
sheet = Image.new("RGB", (W, H * 4 + 40))
for i, k in enumerate((len(frames) - 1, len(frames) // 4, len(frames) // 2, 3 * len(frames) // 4)):
    sheet.paste(frames[k], (0, i * H))
# a strip of the exact UI colours, large enough that median cut keeps each one
ui = [SPEECH, LLM, VISION, GPU, BACK, "#34D399", DIM, INK, "#ff5f57", "#febc2e", "#28c840", FAINT, LINE2]
sw = W // len(ui)
for i, c in enumerate(ui):
    ImageDraw.Draw(sheet).rectangle((i * sw, H * 4, (i + 1) * sw - 1, H * 4 + 39), fill=c)
pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
q = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
q[0].save(OUT, save_all=True, append_images=q[1:], duration=FRAME_MS, loop=0, optimize=True, disposal=1)
frames[-1].save(OUT.with_suffix(".last.png"))
print(OUT, len(frames), "frames", OUT.stat().st_size // 1024, "KB")
