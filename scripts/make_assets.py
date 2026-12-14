"""Build assets/divider.svg, footer-wave.svg, highlights.svg and typing.svg in the README palette.

Run: python3 scripts/make_assets.py
(The terminal GIF is built by scripts/make_terminal_gif.py.)
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG, PANEL = "#09090b", "#18181b"
INK, DIM, FAINT = "#f4f4f5", "#a1a1aa", "#71717a"
SPEECH, LLM, VISION, GPU, BACK = "#58A6FF", "#22D3EE", "#A78BFA", "#FBBF24", "#FB7185"
DOMAINS = [SPEECH, LLM, VISION, GPU, BACK]
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

BORDER = f'''<linearGradient id="border" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".14"/>
      <stop offset=".5" stop-color="#ffffff" stop-opacity=".06"/>
      <stop offset="1" stop-color="{SPEECH}" stop-opacity=".35"/>
    </linearGradient>'''

# ---------------------------------------------------------------- divider
# A hairline in the card-border blue, brightest at the centre and fading to nothing at both
# ends, with one short blue-to-cyan accent and a faint glow. Static on purpose.
DW, DH = 1000, 24
AW_ = 72
divider = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{DW}" height="{DH}" viewBox="0 0 {DW} {DH}" role="img" aria-label="Section divider">
  <defs>
    <linearGradient id="hair" x1="0" x2="1">
      <stop offset="0" stop-color="{SPEECH}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{SPEECH}" stop-opacity=".45"/>
      <stop offset="1" stop-color="{SPEECH}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" x2="1">
      <stop offset="0" stop-color="{SPEECH}"/><stop offset="1" stop-color="{LLM}"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-400%" width="200%" height="900%"><feGaussianBlur stdDeviation="4"/></filter>
  </defs>
  <rect x="60" y="{DH / 2 - .5}" width="{DW - 120}" height="1" fill="url(#hair)"/>
  <rect x="{(DW - AW_) / 2}" y="{DH / 2 - 1}" width="{AW_}" height="2" rx="1" fill="url(#accent)" filter="url(#glow)" opacity=".8"/>
  <rect x="{(DW - AW_) / 2}" y="{DH / 2 - 1}" width="{AW_}" height="2" rx="1" fill="url(#accent)"/>
</svg>'''
(OUT / "divider.svg").write_text(divider)

# ---------------------------------------------------------------- footer wave
FW, FH = 960, 200


def wave(amp, length, base, phase):
    """A sine path two screens wide, so translating by whole wavelengths loops seamlessly."""
    pts = [f"{k},{base + amp * math.sin(2 * math.pi * k / length + phase):.1f}" for k in range(0, FW * 2 + 1, 8)]
    return f"M0,{FH} L" + " L".join(pts) + f" L{FW * 2},{FH} Z"


layers = [  # amp, wavelength (divides FW), baseline, phase, colour, opacity, seconds
    (10, 480, 140, 0.0, VISION, .18, 22),
    (11, 320, 152, 1.3, LLM, .22, 16),
    (8, 240, 166, 2.4, SPEECH, .32, 11),
]
paths = "".join(
    f'<g class="drift" style="animation-duration:{s}s;--w:-{L * (FW // L)}px">'
    f'<path d="{wave(a, L, b, ph)}" fill="{col}" fill-opacity="{op}"/></g>'
    for a, L, b, ph, col, op, s in layers)

footer = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{FW}" height="{FH}" viewBox="0 0 {FW} {FH}" role="img" aria-labelledby="t">
  <title id="t">"The most important thing in communication is hearing what isn't said." Peter Drucker</title>
  <defs>
    {BORDER}
    <clipPath id="card"><rect width="{FW}" height="{FH}" rx="20"/></clipPath>
    <linearGradient id="ink" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".75" stop-color="{INK}"/><stop offset="1" stop-color="{DIM}"/></linearGradient>
  </defs>
  <style>
    .drift {{ animation: drift linear infinite; }}
    @keyframes drift {{ to {{ transform: translateX(var(--w)); }} }}
    @media (prefers-reduced-motion: reduce) {{ .drift {{ animation: none; }} }}
  </style>
  <g clip-path="url(#card)">
    <rect width="{FW}" height="{FH}" fill="{BG}"/>
    {paths}
  </g>
  <rect x=".5" y=".5" width="{FW - 1}" height="{FH - 1}" rx="20" fill="none" stroke="url(#border)"/>
  <text x="{FW / 2}" y="66" text-anchor="middle" fill="url(#ink)" style="font-family:{SANS};font-size:22px;font-weight:600;letter-spacing:-.4px">&#8220;The most important thing in communication is hearing what isn&#8217;t said.&#8221;</text>
  <text x="{FW / 2}" y="98" text-anchor="middle" fill="{DIM}" style="font-family:{MONO};font-size:13px">Peter Drucker</text>
</svg>'''
(OUT / "footer-wave.svg").write_text(footer)

# ---------------------------------------------------------------- highlights (bento)
# Two proof cards. Every number here must be checkable: update them by hand when they change.
#   GPA: transcript. PRs: github.com/AE-AI-HIT16/MeetingMindAI/pulls?q=is:pr+is:merged+author:itzzchann
#   Commits: `git shortlog -sn --no-merges origin/develop` on MeetingMindAI (develop is the working branch).
CELLS = [  # accent, label, big, unit, sub line
    (SPEECH, "ACADEMICS", "3.54", "/ 4.0 GPA", "Artificial Intelligence · HaUI · third year"),
    (LLM, "MEETINGMINDAI · MY PART", "43", "PRs merged", "234/424 commits on develop · speech, backend, deploy"),
]
HW, HH, GAP = 960, 132, 16
CW_ = (HW - GAP) / 2
cards = []
for i, (acc, label, big, unit, sub) in enumerate(CELLS):
    x = i * (CW_ + GAP)
    cards.append(f'''
  <g transform="translate({x:.1f},0)">
    <rect x=".5" y=".5" width="{CW_ - 1:.1f}" height="{HH - 1}" rx="16" fill="{PANEL}" stroke="url(#border)"/>
    <rect x="22" y="0" width="56" height="3" rx="1.5" fill="{acc}"/>
    <text x="24" y="36" fill="{acc}" style="font-family:{MONO};font-size:12px;letter-spacing:1.6px">{label}</text>
    <text x="22" y="84" style="font-family:{SANS}"><tspan fill="{INK}" style="font-size:44px;font-weight:700;letter-spacing:-1px">{big}</tspan><tspan dx="10" fill="{DIM}" style="font-size:18px;font-weight:500">{unit}</tspan></text>
    <text x="24" y="112" fill="{DIM}" style="font-family:{MONO};font-size:13px">{sub}</text>
  </g>''')
highlights = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{HW}" height="{HH}" viewBox="0 0 {HW} {HH}" role="img" aria-labelledby="t">
  <title id="t">GPA 3.54 out of 4.0 in Artificial Intelligence at HaUI. MeetingMindAI: 43 merged pull requests, 234 of 424 commits on develop.</title>
  <defs>{BORDER}</defs>{"".join(cards)}
</svg>'''
(OUT / "highlights.svg").write_text(highlights)

# ---------------------------------------------------------------- typing line
# The positioning sentence, typed out once per cycle under the header. Self-made instead of a
# hosted typing service, so it keeps the palette and never breaks when a third-party host is down.
# textLength pins the text width, so the reveal lines up whatever monospace font the viewer has.
# Without CSS animation (some renderers, reduced motion) the full sentence simply shows.
LINE = "I build across speech, LLMs and computer vision; speech is where I've gone deepest."
TW_, TH_ = 960, 64
PREFIX_W = 26                     # "❯ " before the sentence
TEXT_W = 860                      # pinned rendered width of the sentence
X0 = (TW_ - PREFIX_W - TEXT_W) / 2
N = len(LINE)
CYCLE, TYPE_END = 14, 0.36  # seconds; typing takes 36% of the cycle, then the line holds
esc = LINE.replace("&", "&amp;").replace("'", "&#8217;")
typing_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{TW_}" height="{TH_}" viewBox="0 0 {TW_} {TH_}" role="img" aria-labelledby="t">
  <title id="t">{esc}</title>
  <defs>
    {BORDER}
    <clipPath id="reveal"><rect class="wipe" x="{X0 + PREFIX_W}" y="0" width="{TEXT_W + 4}" height="{TH_}"/></clipPath>
  </defs>
  <style>
    .wipe, .caret {{ animation: type {CYCLE}s infinite; }}
    @keyframes type {{
      0% {{ transform: translateX(-{TEXT_W + 4}px); animation-timing-function: steps({N}, end); }}
      {TYPE_END * 100:.0f}% {{ transform: translateX(0); }}
      100% {{ transform: translateX(0); }}
    }}
    .caret {{ animation-name: caret; }}
    @keyframes caret {{
      0% {{ transform: translateX(-{TEXT_W}px); animation-timing-function: steps({N}, end); }}
      {TYPE_END * 100:.0f}% {{ transform: translateX(0); }}
      100% {{ transform: translateX(0); }}
    }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .wipe, .caret, .blink {{ animation: none; }} }}
  </style>
  <rect x=".5" y=".5" width="{TW_ - 1}" height="{TH_ - 1}" rx="14" fill="{PANEL}" stroke="url(#border)"/>
  <text x="{X0}" y="{TH_ / 2 + 6}" fill="{SPEECH}" style="font-family:{MONO};font-size:17px">❯</text>
  <g clip-path="url(#reveal)">
    <text x="{X0 + PREFIX_W}" y="{TH_ / 2 + 6}" fill="{INK}" textLength="{TEXT_W}" lengthAdjust="spacingAndGlyphs" style="font-family:{MONO};font-size:17px">{esc}</text>
  </g>
  <g class="caret"><rect class="blink" x="{X0 + PREFIX_W + TEXT_W + 3}" y="{TH_ / 2 - 9}" width="9" height="19" rx="1" fill="{SPEECH}"/></g>
</svg>'''
(OUT / "typing.svg").write_text(typing_svg)
print("divider", DW, DH, "| footer", FW, FH, "| highlights", HW, HH, "| typing", TW_, TH_)
