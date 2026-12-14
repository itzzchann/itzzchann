"""Wrap the Platane/snk snake in a card styled like the GitSkins cards above it.

Run by .github/workflows/snake.yml after the snake is generated:
    python3 scripts/snake_card.py dist/snake-dark.svg dist/snake-card.svg [total_contributions]
"""
import re
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
total = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3].isdigit() else None

snake = src.read_text()
open_tag = re.match(r"\s*<svg[^>]*>", snake)
view_box = re.search(r'viewBox="([^"]+)"', open_tag.group(0)).group(1)
inner = snake[open_tag.end():snake.rstrip().rfind("</svg>")]
_, _, sw, sh = (float(v) for v in view_box.split())

W = 960
PAD_X, TOP = 40, 112
H = int(TOP + sh + 34)
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
sub = f"{total} contributions in the last year" if total else "Contributions in the last year"
sub += ", eaten daily by the snake"

card = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="sc-title">
  <title id="sc-title">Contribution Activity. {sub}.</title>
  <defs>
    <linearGradient id="sc-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f141c"/><stop offset="1" stop-color="#0a0d12"/></linearGradient>
    <radialGradient id="sc-g1" cx=".22" cy="0" r=".45"><stop offset="0" stop-color="#3b82f6" stop-opacity=".45"/><stop offset="1" stop-color="#3b82f6" stop-opacity="0"/></radialGradient>
    <radialGradient id="sc-g2" cx=".7" cy=".05" r=".4"><stop offset="0" stop-color="#22c55e" stop-opacity=".16"/><stop offset="1" stop-color="#22c55e" stop-opacity="0"/></radialGradient>
    <radialGradient id="sc-g3" cx=".55" cy="1" r=".4"><stop offset="0" stop-color="#8b5cf6" stop-opacity=".28"/><stop offset="1" stop-color="#8b5cf6" stop-opacity="0"/></radialGradient>
    <radialGradient id="sc-g4" cx="1" cy=".85" r=".35"><stop offset="0" stop-color="#14b8a6" stop-opacity=".35"/><stop offset="1" stop-color="#14b8a6" stop-opacity="0"/></radialGradient>
    <clipPath id="sc-clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  </defs>
  <g clip-path="url(#sc-clip)">
    <rect width="{W}" height="{H}" fill="url(#sc-bg)"/>
    <rect width="{W}" height="{H}" fill="url(#sc-g1)"/>
    <rect width="{W}" height="{H}" fill="url(#sc-g2)"/>
    <rect width="{W}" height="{H}" fill="url(#sc-g3)"/>
    <rect width="{W}" height="{H}" fill="url(#sc-g4)"/>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="#58a6ff" stroke-opacity=".35"/>
  <rect x="24" y="24" width="{W - 48}" height="{H - 48}" rx="18" fill="#08080c" fill-opacity=".5" stroke="#58a6ff" stroke-opacity=".48"/>
  <text x="{PAD_X + 6}" y="70" fill="#e6edf3" style="font-family:{SANS};font-size:28px;font-weight:700;letter-spacing:-.3px">Contribution Activity</text>
  <text x="{PAD_X + 7}" y="96" fill="#8b949e" style="font-family:{SANS};font-size:15px;font-weight:600;letter-spacing:.4px">{sub}</text>
  <svg x="{(W - sw) / 2:.0f}" y="{TOP - 8}" width="{sw:.0f}" height="{sh:.0f}" viewBox="{view_box}">{inner}</svg>
</svg>'''
dst.write_text(card)
print(dst, W, H)
