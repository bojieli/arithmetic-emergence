#!/usr/bin/env python3
import math, random, html
from pathlib import Path

BG, CY, GO, WH, MU, CO, MI = '#050A18', '#4FE3FF', '#FFC857', '#F2F8FF', '#9DB2D6', '#FF7A6B', '#8CFFD2'
F = 'font-family="Arial, Helvetica Neue, Helvetica, sans-serif"'
DASH = 'stroke-dasharray="9 9"'


def T(x, y, s, size=38, fill=WH, a='start', w='bold'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" '
            f'font-weight="{w}" {F}>{html.escape(str(s))}</text>')


def L(x1, y1, x2, y2, c, w=2, o=1, e=''):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" '
            f'stroke-width="{w}" opacity="{o}" stroke-linecap="round" {e}/>')


def C(x, y, r, f, o=1, e=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" opacity="{o}" {e}/>'


def R(x, y, w, h, f, rx=0, o=1):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" opacity="{o}"/>'


def G(s):
    return f'<g filter="url(#g)">{s}</g>'


def doc(name, W, H, body, title='', sub=''):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>'
         f'<radialGradient id="h"><stop offset="0" stop-color="{CY}" stop-opacity=".2"/>'
         f'<stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>'
         f'<filter id="g" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
         f'<feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/>'
         f'<feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
    s += R(0, 0, W, H, BG) + C(W / 2, H * .45, W * .6, 'url(#h)')
    if title:
        for k in range(6):
            s += (f'<ellipse cx="{W - 190}" cy="125" rx="100" ry="{100 * abs(math.cos(k * math.pi / 6)) + .1:.1f}" '
                  f'fill="none" stroke="{CY}" stroke-width="1.5" opacity=".13" transform="rotate({k * 30} {W - 190} 125)"/>')
        s += R(80, 72, 8, 112, GO, 4) + T(108, 120, title, 58) + T(108, 178, sub, 38, MU, w='normal')
    Path(name).write_text(s + ''.join(body) + '</svg>', encoding='utf-8')


def cover():
    random.seed(7)
    b = [C(random.uniform(0, 2000), random.uniform(0, 800), random.uniform(.6, 2.2),
           random.choice([WH, CY, GO]), random.uniform(.15, .7)) for _ in range(260)]
    ct, st, s, glow = math.cos(1.05), math.sin(1.05), 190, []
    for th, col, op in [(2.4, CY, .12), (2.0, CY, .18), (1.65, CY, .3), (1.25, GO, .55), (.8, CY, .6), (.35, WH, .9)]:
        n, a, c, d = int(16 + 26 * th), math.cos(th / 2), math.sin(th / 2), ''
        for k in range(n):
            ph, pts = 2 * math.pi * k / n, []
            for j in range(120):
                t = math.pi * j / 60
                q = 1 - c * math.sin(t + ph)
                x, y, z = a * math.cos(t) / q, a * math.sin(t) / q, c * math.cos(t + ph) / q
                pts.append(f'{1000 + s * x:.1f},{400 + s * (y * ct - z * st):.1f}')
            d += 'M' + ' L'.join(pts) + 'Z'
        p = f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.6" opacity="{op}"/>'
        (glow if th < 1.3 else b).append(p)
    b.append(G(''.join(glow)))
    doc('cover.svg', 2000, 800, b)


def f1():
    x0, x1 = 560, 1200
    sx = (x1 - x0) / 2
    b = [T(880, 290, 'FIRST ECHO CENTRE', 38, MU, 'middle'), T(1400, 290, 'ELECTRIC AT T', 38, GO, 'middle')]
    for v, l in [(0, '0'), (1, 'T'), (2, '2T')]:
        x, g = x0 + v * sx, v == 1
        b += [L(x, 330, x, 900, GO if g else MU, 3 if g else 1.5, .9 if g else .35),
              T(x, 955, l, 40, GO if g else MU, 'middle')]
    rows = [('Prism space', 1 / 30, 'T/30', 1), ('Poincaré space', .2, 'T/5', 1),
            ('Projective space', 1, 'T', 1), ('Three-sphere', 2, '2T', 0)]
    for i, (n, v, l, full) in enumerate(rows):
        y, x = 400 + i * 150, x0 + v * sx
        b += [T(80, y + 14, n, 42), L(x0, y, x1, y, MU, 3, .3), G(L(x0, y, x, y, CY, 7) + C(x, y, 15, WH)),
              T(x - 24, y - 32, l, 46, CY, 'end') if v == 2 else T(x + 24, y - 32, l, 46, CY)]
        b += [G(C(1320, y, 30, GO)), T(1368, y + 14, 'FULL', 40, GO)] if full else \
             [C(1320, y, 28, 'none', 1, f'stroke="{GO}" stroke-width="4"'), T(1368, y + 14, 'ZERO', 40, MU)]
    b.append(T(800, 1030, 'Three spaces give the same electric reading at T.', 38, MU, 'middle', 'normal'))
    doc('01.svg', 1600, 1100, b, 'When does the light pulse return?',
        'T is the period of the original electromagnetic wave.')


def f2():
    cx, cy, Rr = 800, 900, 500
    fr = [(0, '0', 1), (.2, 'T/5', 12), (1 / 3, 'T/3', 20), (.4, '2T/5', 12), (.5, 'T/2', 30),
          (.6, '3T/5', 12), (2 / 3, '2T/3', 20), (.8, '4T/5', 12), (1, 'T', 1)]
    b = [G(f'<path d="M{cx - Rr},{cy} A{Rr},{Rr} 0 0 1 {cx + Rr},{cy}" fill="none" stroke="{CY}" '
           f'stroke-width="3" opacity=".8"/>')]
    for f, l, n in fr:
        a = math.pi * (1 - f)
        ux, uy, r = math.cos(a), -math.sin(a), 11 * math.sqrt(n)
        x, y = cx + Rr * ux, cy + Rr * uy
        b.append(G(C(x, y, r, GO if n == 30 else CY)))
        if n > 1:
            b.append(T(x, y + 14, n, 40, BG, 'middle'))
            d = Rr + r + 56
        else:
            b.append(T(cx + (Rr - 70) * ux, y + 14, 1, 40, CY, 'middle'))
            d = Rr + 95
        b.append(T(cx + d * ux, cy + d * uy + 14, l, 40, WH, 'middle'))
    b += [T(800, 740, '120', 170, GO, 'middle'), T(800, 800, 'copies in all', 40, WH, 'middle'),
          T(800, 862, '1+12+20+12+30+12+20+12+1', 38, MU, 'middle', 'normal'),
          T(800, 1020, 'The 30 copies at T/2 produce a weak electric signal.', 38, MU, 'middle', 'normal')]
    doc('02.svg', 1600, 1100, b, '120 copies of one source location',
        'Poincaré space · number of copies at each travel time')


def f3():
    z, u, run = 400, 11, 0
    cols = [('0 and T', 2, 6, '+3 each'), ('T/2', 30, -30, '−1 each'), ('T/3 and 2T/3', 40, 0, '0 each'),
            ('T × 1,2,3,4 / 5', 48, 24, '≈ 1.62 or −0.62')]
    b = [L(120, z, 1480, z, WH, 2, .5), T(120, z - 16, '0', 38, MU)]
    for i, (t, n, wt, e) in enumerate(cols):
        x, y0 = 290 + i * 340, z - run * u
        run += wt
        y1, col = z - run * u, GO if wt < 0 else CY if wt else WH
        lab = ('+' if wt > 0 else '−' if wt < 0 else '') + str(abs(wt))
        if i:
            b.append(L(x - 250, y0, x - 90, y0, MU, 2, .7, DASH))
        b.append(G(R(x - 90, min(y0, y1), 180, abs(y1 - y0), col, 10)) if wt else G(L(x - 90, y0, x + 90, y0, WH, 6)))
        b.append(T(x, (y0 + y1) / 2 + 22, lab, 64, BG, 'middle') if abs(wt) > 19
                 else T(x, min(y0, y1) - 22, lab, 60, col, 'middle'))
        b += ([T(x, 736, 'T/5 and 2T/5', 37, WH, 'middle'), T(x, 776, '3T/5 and 4T/5', 37, WH, 'middle')] if i==3 else [T(x, 760, t, 42, WH, 'middle')])
        b += [ T(x, 826, f'{n} copies', 38, MU, 'middle', 'normal'),
              T(x, 879, e, 38, col, 'middle')]
    b += [T(1425, z - 24, '= 0', 56, GO), T(800, 985, '6 − 30 + 0 + 24 = 0', 64, WH, 'middle'),
          T(800, 1045, 'weight per copy = 1 + 2cos(2πt/T)', 38, MU, 'middle', 'normal')]
    doc('03.svg', 1600, 1100, b, 'Degree two has no invariant pattern',
        'Poincaré space · weighted sum over the 120 copies')


def f4():
    X = lambda t: 480 + (t - 10) * 100 / 3
    b = [T(80, 240, 'SPATIAL DEGREE', 38, MU, w='normal'), T(80, 290, '12 + 20 = 32', 42)]
    b += [R(480 + i * 30, 232, 26, 50, CY if i < 12 else MI, 5) for i in range(32)]
    b += [L(480, 950, 1480, 950, MU, 2, .6), T(80, 1005, 'PHASE TURNS IN 2T', 34, MU)]
    for t in range(10, 41, 2):
        b.append(L(X(t), 950, X(t), 936 if t % 10 else 924, MU, 2, .7))
        if t % 10 == 0:
            b.append(T(X(t), 1005, t, 38, MU, 'middle'))
    lanes = [('OVERLAP', 'in vacuum'), ('MULTIPLY', 'amplitudes'), ('REMOVE', 'two extra turns')]
    for i, (p, q) in enumerate(lanes):
        y = 500 + i * 200
        b += [L(480, y, 1480, y, MU, 2, .3), T(80, y - 62, p, 42), T(80, y - 14, q, 38, MU, w='normal')]
    tone = lambda t, y, c: G(L(X(t), y, X(t), y - 110, c, 8))
    for t, c, s in [(14, CY, '12 + 2'), (22, MI, '20 + 2')]:
        b += [tone(t, 500, c), T(X(t) + 20, 438, t, 60, c), T(X(t) + 20, 486, s, 38, MU, w='normal')]
    b.append(T(1480, 460, 'no signal at 34', 38, MU, 'end', 'normal'))
    b += [tone(36, 700, CO), T(X(36) + 20, 638, 36, 60, CO), T(1327, 638, '14 + 22 =', 44, WH, 'end'),
          T(1327, 686, 'reference counted twice', 38, CO, 'end', 'normal')]
    b += [tone(34, 900, GO), L(X(36), 900, X(36), 790, CO, 3, .7, DASH),
          f'<path d="M{X(36):.0f},780 Q1313,738 1286,772" fill="none" stroke="{CO}" stroke-width="4"/>',
          f'<path d="M1282,790 L1274,764 L1299,770 Z" fill="{CO}"/>',
          T(1262, 838, 34, 60, GO, 'end'), T(1180, 838, '36 − 2 =', 44, WH, 'end'),
          T(1262, 886, 'target 32 + 2', 38, GO, 'end'), T(1367, 838, '−2', 44, CO)]
    doc('04.svg', 1600, 1100, b, 'Adding degrees 12 and 20',
        'Only overlap occurs in vacuum. The other steps use software.')


for fn in (cover, f1, f2, f3, f4):
    fn()
