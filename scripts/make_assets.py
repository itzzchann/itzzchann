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
# One full-width card: the project on the left, a small diagram of how it works on the right
# (each stage answers one question about the meeting). No card service, no badge column.
FW2, FH2 = 960, 220
STAGES = [("Silero VAD", "when", SPEECH), ("CAM++", "who", LLM), ("Qwen3-ASR", "what", VISION), ("LLM", "summary", GPU)]
NX0, NW, NG, NY, NH = 452, 104, 24, 74, 52   # first node x, node width, gap, node y, node height
nodes, arrows = [], []
for i, (name, role, col) in enumerate(STAGES):
    x = NX0 + i * (NW + NG)
    nodes.append(f"""  <rect x="{x}" y="{NY}" width="{NW}" height="{NH}" rx="12" fill="{col}" fill-opacity=".10" stroke="{col}" stroke-opacity=".75"/>
  <text x="{x + NW / 2}" y="{NY + 32}" text-anchor="middle" fill="{INK}" style="font-family:{MONO};font-size:15px;font-weight:700">{name}</text>
  <text x="{x + NW / 2}" y="{NY + NH + 26}" text-anchor="middle" fill="{col}" style="font-family:{MONO};font-size:14px">{role}</text>""")
    if i:
        ax = x - NG
        arrows.append(f'  <path d="M{ax + 4} {NY + NH / 2} h{NG - 10} m-5 -5 l5 5 l-5 5" fill="none" stroke="{DIM}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')
flow_y = NY + NH + 46
flow_x0, flow_x1 = NX0, NX0 + 4 * NW + 3 * NG
chips = [("speech", SPEECH), ("LLM docs", LLM), ("realtime", VISION), ("GPU deploy", GPU)]
chip_svg, cx = [], 36
for label, col in chips:
    w = 18 + len(label) * 8.2
    chip_svg.append(f'  <rect x="{cx}" y="166" width="{w:.0f}" height="26" rx="13" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".6"/>\n'
                    f'  <text x="{cx + w / 2:.0f}" y="184" text-anchor="middle" fill="{col}" style="font-family:{MONO};font-size:13px">{label}</text>')
    cx += w + 8
card = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{FW2}" height="{FH2}" viewBox="0 0 {FW2} {FH2}" role="img" aria-labelledby="t">
  <title id="t">MeetingMindAI by AE-AI-HIT16: Vietnamese meeting recordings in, speaker-labelled transcripts and meeting documents out. Pipeline: Silero VAD finds when people speak, CAM++ who is speaking, Qwen3-ASR what is said, an LLM writes the summary.</title>
  <defs>
    {BORDER}
    <linearGradient id="flow" x1="0" x2="1">
      <stop offset="0" stop-color="{SPEECH}"/><stop offset=".33" stop-color="{LLM}"/><stop offset=".66" stop-color="{VISION}"/><stop offset="1" stop-color="{GPU}"/>
    </linearGradient>
    <filter id="soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3"/></filter>
  </defs>
  <style>
    .pulse {{ animation: travel 4.5s cubic-bezier(.45,0,.55,1) infinite; }}
    @keyframes travel {{ 0% {{ transform: translateX(0); opacity: 0; }} 8% {{ opacity: 1; }} 92% {{ opacity: 1; }} 100% {{ transform: translateX({flow_x1 - flow_x0}px); opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; opacity: 0; }} }}
  </style>
  <rect x=".5" y=".5" width="{FW2 - 1}" height="{FH2 - 1}" rx="18" fill="{PANEL}" stroke="url(#border)"/>
  <rect x="36" y="0" width="64" height="3" rx="1.5" fill="{SPEECH}"/>
  <text x="36" y="48" fill="{FAINT}" style="font-family:{MONO};font-size:14px">AE-AI-HIT16 /</text>
  <text x="36" y="86" fill="{INK}" style="font-family:{SANS};font-size:34px;font-weight:700;letter-spacing:-.8px">MeetingMindAI</text>
  <text x="36" y="118" fill="{DIM}" style="font-family:{SANS};font-size:17px">Vietnamese meetings in, speaker-</text>
  <text x="36" y="142" fill="{DIM}" style="font-family:{SANS};font-size:17px">labelled transcripts and docs out.</text>
{chr(10).join(chip_svg)}
  <line x1="420" y1="40" x2="420" y2="{FH2 - 40}" stroke="#ffffff" stroke-opacity=".07"/>
  <text x="{NX0}" y="50" fill="{FAINT}" style="font-family:{MONO};font-size:13px;letter-spacing:1.5px">HOW IT WORKS</text>
{chr(10).join(nodes)}
{chr(10).join(arrows)}
  <rect x="{flow_x0}" y="{flow_y}" width="{flow_x1 - flow_x0}" height="2" rx="1" fill="url(#flow)" opacity=".35"/>
  <g class="pulse"><circle cx="{flow_x0}" cy="{flow_y + 1}" r="6" fill="{INK}" filter="url(#soft)" opacity=".8"/><circle cx="{flow_x0}" cy="{flow_y + 1}" r="3" fill="{INK}"/></g>
  <circle cx="{FW2 - 86}" cy="44" r="5" fill="#3572A5"/>
  <text x="{FW2 - 76}" y="49" fill="{DIM}" style="font-family:{SANS};font-size:14px">Python</text>
</svg>"""
(OUT / "featured-meetingmindai.svg").write_text(card)
print("divider", DW, DH, "| footer", FW, FH, "| highlights", HW, HH, "| sections", len(SECTIONS), "| card", FW2, FH2)
