"""Build the README's SVG assets in one palette: divider, footer wave, highlights,
section markers (section-01..04.svg) and the featured-project card.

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
    (SPEECH, "ACADEMICS", "3.54", "/ 4.0 GPA", "Computer Science · HaUI · third year"),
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
  <title id="t">GPA 3.54 out of 4.0 in Computer Science at HaUI. MeetingMindAI: 43 merged pull requests, 234 of 424 commits on develop.</title>
  <defs>{BORDER}</defs>{"".join(cards)}
</svg>'''
(OUT / "highlights.svg").write_text(highlights)


# ---------------------------------------------------------------- section markers
# One bar per README section: a glowing pill with the section number, "/ 04", and a rule that
# fades out to the right. Each section takes one colour of the palette, in page order.
SECTIONS = [(SPEECH, "Featured project"), (LLM, "Other projects"), (VISION, "Tech stack"), (GPU, "Activity")]
SW, SH = 960, 52
for i, (acc, name) in enumerate(SECTIONS, 1):
    sec = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{SH}" viewBox="0 0 {SW} {SH}" role="img" aria-label="Section {i:02d} of {len(SECTIONS):02d}: {name}">
  <defs>
    <linearGradient id="rule" x1="0" x2="1">
      <stop offset="0" stop-color="{acc}" stop-opacity=".9"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/>
    </linearGradient>
    <filter id="glow" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="6"/></filter>
  </defs>
  <rect x="4" y="8" width="196" height="36" rx="18" fill="{acc}" opacity=".35" filter="url(#glow)"/>
  <rect x="4.5" y="8.5" width="195" height="35" rx="17.5" fill="{PANEL}" stroke="{acc}" stroke-opacity=".9"/>
  <circle cx="26" cy="26" r="4.5" fill="{acc}"/>
  <text x="40" y="32" fill="{INK}" style="font-family:{MONO};font-size:17px;font-weight:700;letter-spacing:2.5px">SECTION {i:02d}</text>
  <text x="214" y="32" fill="{DIM}" style="font-family:{MONO};font-size:17px;font-weight:600">/ {len(SECTIONS):02d}</text>
  <rect x="268" y="25" width="{SW - 268}" height="2" rx="1" fill="url(#rule)"/>
</svg>"""
    (OUT / f"section-{i:02d}.svg").write_text(sec)

# ---------------------------------------------------------------- featured project card
# Self-drawn repo card (no third-party card service), sized for the left cell of a two-cell table.
CW2, CH2 = 480, 168
chips = [("speech", SPEECH), ("LLM docs", LLM), ("realtime", VISION), ("GPU deploy", GPU)]
chip_svg, cx = [], 24
for label, col in chips:
    w = 16 + len(label) * 7.6
    chip_svg.append(f'<rect x="{cx}" y="128" width="{w:.0f}" height="22" rx="11" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".6"/>'
                    f'<text x="{cx + w / 2:.0f}" y="143" text-anchor="middle" fill="{col}" style="font-family:{MONO};font-size:12px">{label}</text>')
    cx += w + 8
card = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{CW2}" height="{CH2}" viewBox="0 0 {CW2} {CH2}" role="img" aria-labelledby="t">
  <title id="t">MeetingMindAI by AE-AI-HIT16: Vietnamese meeting recordings to speaker-labelled transcripts and meeting documents. Python.</title>
  <defs>{BORDER}</defs>
  <rect x=".5" y=".5" width="{CW2 - 1}" height="{CH2 - 1}" rx="14" fill="{PANEL}" stroke="url(#border)"/>
  <rect x="24" y="0" width="56" height="3" rx="1.5" fill="{SPEECH}"/>
  <text x="24" y="38" style="font-family:{MONO};font-size:13px"><tspan fill="{FAINT}">AE-AI-HIT16 /</tspan></text>
  <text x="24" y="68" fill="{INK}" style="font-family:{SANS};font-size:26px;font-weight:700;letter-spacing:-.5px">MeetingMindAI</text>
  <text x="24" y="94" fill="{DIM}" style="font-family:{SANS};font-size:14px">Vietnamese meeting recordings in, speaker-labelled</text>
  <text x="24" y="113" fill="{DIM}" style="font-family:{SANS};font-size:14px">transcripts and meeting documents out.</text>
  {"".join(chip_svg)}
  <circle cx="{CW2 - 74}" cy="38" r="5" fill="#3572A5"/>
  <text x="{CW2 - 64}" y="43" fill="{DIM}" style="font-family:{SANS};font-size:13px">Python</text>
</svg>"""
(OUT / "featured-meetingmindai.svg").write_text(card)
print("divider", DW, DH, "| footer", FW, FH, "| highlights", HW, HH, "| sections", len(SECTIONS), "| card", CW2, CH2)
