"""Writes assets/typing.svg: a terminal line that types and deletes brand lines (SMIL, no external service)."""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets'
LINES = ["I run a team of AI agents.", "They build apps, games and videos.", "I approve everything from my phone.", "Real builds. Real numbers."]
FS, CW, X0, W, H = 26, 15.6, 64, 880, 64
TYPE, DEL, HOLD, GAP = 0.065, 0.025, 1.8, 0.35
ev = []  # (line, t, chars)
t = 0.0
for i, ln in enumerate(LINES):
    for k in range(len(ln) + 1): ev.append((i, t, k)); t += TYPE
    t += HOLD
    for k in range(len(ln), -1, -1): ev.append((i, t, k)); t += DEL
    t += GAP
T = t
def anim(attr, pts, base):
    pts = [(0.0, base)] + pts + [(1.0, base)] if pts[0][0] > 0 else pts + [(1.0, base)]
    kt = ';'.join(f'{a:.4f}' for a, _ in pts); vs = ';'.join(f'{v:.1f}' for _, v in pts)
    return f'<animate attributeName="{attr}" dur="{T:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{vs}"/>'
body = ''
for i, ln in enumerate(LINES):
    pts = [(tt / T, k * CW) for (j, tt, k) in ev if j == i]
    body += (f'<clipPath id="c{i}"><rect x="{X0}" y="0" width="0" height="{H}">{anim("width", pts, 0)}</rect></clipPath>'
             f'<text x="{X0}" y="42" textLength="{len(ln)*CW:.1f}" lengthAdjust="spacingAndGlyphs" clip-path="url(#c{i})" fill="#f4f1ec" font-size="{FS}" font-weight="700">{ln}</text>')
cur = anim('x', [(tt / T, X0 + k * CW + 2) for (_, tt, k) in ev], X0 + 2)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,\'DejaVu Sans Mono\',monospace">'
       f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="#050505" stroke="#2a2a2a" stroke-width="2"/>'
       f'<text x="20" y="42" fill="#F40D13" font-size="{FS}" font-weight="800">&gt;_</text>{body}'
       f'<rect x="{X0+2}" y="18" width="13" height="30" fill="#F40D13">{cur}'
       f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="0.9s" repeatCount="indefinite"/></rect></svg>')
open(f'{OUT}/typing.svg', 'w').write(svg)
print(f'cycle {T:.1f}s')
