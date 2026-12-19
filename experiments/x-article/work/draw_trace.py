import csv, math, html
from pathlib import Path

rows = []
with open('traces.csv', newline='') as f:
    r = csv.reader(f)
    next(r)
    for a in r:
        try:
            t, e, m = float(a[0]), float(a[3]), float(a[7])
        except (ValueError, IndexError):
            continue
        if 0.49 <= t <= 0.51 and math.isfinite(e) and math.isfinite(m):
            rows.append((t, e, m))
rows.sort()
pe = max(abs(p[1]) for p in rows)
pm = max(abs(p[2]) for p in rows)

BG, INK, MUTE, CY, GO = '#050A18', '#F2F8FF', '#9DB2D6', '#4FE3FF', '#FFC857'
L, R, TOP, BOT = 200, 1520, 280, 850
MID, H = (TOP + BOT) / 2, (BOT - TOP) / 2
X = lambda t: L + (t - 0.49) / 0.02 * (R - L)
Y = lambda v: MID - v / 0.055 * H
pts = lambda i: ' '.join(f'{X(p[0]):.1f},{Y(p[i]):.1f}' for p in rows)

def T(x, y, s, size=38, fill=INK, anchor='start', extra=''):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{html.escape(s)}</text>')

o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1100" '
     'viewBox="0 0 1600 1100" font-family="Arial, sans-serif">',
     f'<rect width="1600" height="1100" fill="{BG}"/>',
     T(70, 100, 'Why measuring both fields matters', 60, INK, 'start', 'font-weight="bold"'),
     T(70, 162, 'Poincaré space · 30 contributions at half a period', 38, MUTE),
     f'<line x1="70" y1="222" x2="130" y2="222" stroke="{GO}" stroke-width="8"/>',
     T(145, 235, f'Magnetic × c   peak {pm:.3f} (≈{pm / pe:.0f}×)', 38, GO),
     f'<line x1="780" y1="222" x2="840" y2="222" stroke="{CY}" stroke-width="8"/>',
     T(855, 235, f'Electric   peak {pe:.5f}', 38, CY),
     f'<rect x="{L}" y="{TOP}" width="{R - L}" height="{BOT - TOP}" fill="#111a3a" stroke="#2a3766" stroke-width="2"/>']
for v, s in ((0.05, '+0.05'), (0, '0'), (-0.05, '−0.05')):
    o.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{R}" y2="{Y(v):.1f}" stroke="#3a4a80" '
             f'stroke-width="{3 if v == 0 else 1.5}"/>')
    o.append(T(185, Y(v) + 13, s, 38, INK, 'end'))
for t, a in ((0.49, 'start'), (0.50, 'middle'), (0.51, 'end')):
    o.append(f'<line x1="{X(t):.1f}" y1="{TOP}" x2="{X(t):.1f}" y2="{BOT + 10}" stroke="#3a4a80" stroke-width="1.5"/>')
    o.append(T(f'{X(t):.1f}', 896, f'{t:.2f}', 38, INK, a))
o += [T(40, MID, 'Field ÷ launch signal', 38, MUTE, 'middle', f'transform="rotate(-90 40 {MID})" dy="14"'),
      T((L + R) / 2, 946, 'Time (periods T)', 38, MUTE, 'middle'),
      f'<polyline points="{pts(2)}" fill="none" stroke="{GO}" stroke-width="6" stroke-linejoin="round"/>',
      f'<polyline points="{pts(1)}" fill="none" stroke="{BG}" stroke-width="11" stroke-linejoin="round"/>',
      f'<polyline points="{pts(1)}" fill="none" stroke="{CY}" stroke-width="5" stroke-linejoin="round"/>',
      T(70, 1005, 'Exact counts     Electric only 52/5,000     Both fields 5,000/5,000', 38, INK),
      T(70, 1062, 'Simulated noise standard deviation = 0.001 of the launch signal', 38, MUTE),
      '</svg>']
Path('trace.svg').write_text('\n'.join(o), encoding='utf-8')
