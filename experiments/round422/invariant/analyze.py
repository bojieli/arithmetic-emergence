"""R422: post-process the r422_*.txt outputs. Pure python, no numpy needed.

usage: python3 analyze.py <dir with r422_*.txt>
"""
import sys, os, glob, math

D = sys.argv[1] if len(sys.argv) > 1 else '.'
COLS = ['a0', 'aL8', 'aL4', 'aL2', 'rot', 'mom', 'zeta', 'seam', 'seamw',
        'edrift', 'edge', 'rms', 'ctl', 'wall']


def load(path):
    run = {'T': {}, 'W': {}, 'raw': {}, 'zc': {}, 'eps': {}}
    tcur = None
    for ln in open(path):
        f = ln.split()
        if ln.startswith('# R422'):
            run['h'] = float(f[10]); run['dt'] = float(f[12]); run['box'] = float(f[13])
            run['n'] = int(f[14]); run['seed'] = int(f[15]); run['L'] = float(f[16])
        elif ln.startswith('# shifts'):
            run['shifts'] = [float(v) for v in
                             ln[ln.index('[') + 1:ln.index(']')].replace(',', ' ').split()]
        elif ln.startswith('T '):
            tcur = float(f[1])
            run['T'][tcur] = dict(zip(COLS, [float(v) for v in f[2:]]))
        elif ln.startswith('W '):
            run['W'].setdefault(float(f[1]), {})[float(f[2])] = [float(v) for v in f[3:7]]
        elif ln.startswith('#   eps(a) raw:'):
            p = ln.split(':')[1].split(';')
            run['eps'][tcur] = [float(v) for v in p[0].split()]
            run['K0'] = [float(v) for v in p[1].split()[1:]]
        elif ln.startswith('#   zeta components'):
            run['zc'][tcur] = (float(f[4]), float(f[6]))
        elif ln.startswith('#   raw:'):
            d = {}
            g = ln.split(':')[1].split()
            for i in range(0, len(g) - 1, 2):
                d[g[i]] = float(g[i + 1])
            run['raw'][tcur] = d
    return run


runs = {}
for p in sorted(glob.glob(os.path.join(D, 'r422_*.txt'))):
    tag = os.path.basename(p)[5:-4]
    try:
        r = load(p)
        if r['T']:
            runs[tag] = r
    except Exception as e:
        print('skip', tag, e)


def zcomp(r, t):
    """zeta components, recovered from the raw sums if not printed."""
    if t in r['zc']:
        return r['zc'][t]
    a, b = r['raw'][0.0], r['raw'][t]
    zx = b['Kx'] / b['E'] - a['Kx'] / a['E'] - a['Px'] / a['E'] * t
    zw = b['Kw'] / b['E'] - a['Kw'] / a['E'] - a['Pw'] / a['E'] * t
    return zx, zw


print('== runs ==')
for tag, r in runs.items():
    print(f"  {tag:14s} h=1/{1/r['h']:.6g} dt=1/{1/r['dt']:.0f} box={r['box']:.0f}"
          f" n={r['n']} seed={r['seed']} tmax={max(r['T']):g}")

print('\n== 1. the published statistic at four spatial origins (box 18, t=64) ==')
print('  run              a=0          a=L/8        a=L/4        a=L/2     spread  rot        mom')
for tag, r in runs.items():
    if 64.0 not in r['T']:
        continue
    d = r['T'][64.0]
    v = [d['a0'], d['aL8'], d['aL4'], d['aL2']]
    print(f"  {tag:14s} " + " ".join(f"{x:.4e}" for x in v) +
          f"  {max(v)/min(v):7.2f}  {d['rot']:.3e} {d['mom']:.3e}")

print('\n== 1b. eps(a) is exactly quadratic in a: Newton forward check at a=L/2 ==')
for tag, r in runs.items():
    for t in sorted(r['eps']):
        e = r['eps'][t]
        if len(e) != 4:
            continue
        dd = e[1] - e[0]
        d2 = e[2] - 2 * e[1] + e[0]
        pred = e[0] + 4 * dd + 6 * d2
        if abs(e[3]) > 0:
            print(f"  {tag:14s} t={t:5g}  measured {e[3]:+.12e}  quadratic {pred:+.12e}"
                  f"  rel {abs(pred/e[3]-1):.2e}")

print('\n== 1c. the whole origin family falls as h^4 (box 18, t=64) ==')
base = {}
for tag, r in runs.items():
    if r['box'] == 18 and r['seed'] == 0 and r['dt'] == 0.03125 and 64.0 in r['T']:
        base[r['h']] = r['T'][64.0]
hs = sorted(base, reverse=True)
print('  h        ' + '  '.join(f'{c:>11s}' for c in ('a0', 'aL8', 'aL4', 'aL2', 'rot', 'mom', 'zeta')))
for h in hs:
    print(f"  1/{1/h:<6.4g} " + '  '.join(f"{base[h][c]:11.4e}" for c in
                                         ('a0', 'aL8', 'aL4', 'aL2', 'rot', 'mom', 'zeta')))
print('  consecutive ratios (prediction = (h_prev/h)^4):')
for i in range(1, len(hs)):
    p = (hs[i - 1] / hs[i]) ** 4
    print(f"  1/{1/hs[i-1]:.4g}->1/{1/hs[i]:.4g} pred {p:7.4f} : " + '  '.join(
        f"{base[hs[i-1]][c]/base[hs[i]][c]:11.4f}" for c in
        ('a0', 'aL8', 'aL4', 'aL2', 'rot', 'mom', 'zeta')))

def twoterm(hs, vals):
    """fit |a h^4 - b h^p| (R416's form); scan p, linear least squares in (a,b).
    Returns best (p, a, b, max relative misfit). Needs >= 3 spacings."""
    best = None
    p = 0.0
    while p <= 8.0001:
        if abs(p - 4) < 1e-9:
            p += 0.05
            continue
        A = [[hh ** 4, -hh ** p] for hh in hs]
        y = list(vals)
        s11 = sum(r[0] * r[0] for r in A); s12 = sum(r[0] * r[1] for r in A)
        s22 = sum(r[1] * r[1] for r in A)
        b1 = sum(r[0] * v for r, v in zip(A, y)); b2 = sum(r[1] * v for r, v in zip(A, y))
        det = s11 * s22 - s12 * s12
        if abs(det) > 0:
            a = (b1 * s22 - b2 * s12) / det
            b = (s11 * b2 - s12 * b1) / det
            mis = max(abs((a * hh ** 4 - b * hh ** p) / v - 1) for hh, v in zip(hs, y))
            if best is None or mis < best[3]:
                best = (p, a, b, mis)
        p += 0.05
    return best


print('\n== 1d. local exponents and a two-term |a h^4 - b h^p| fit (R411/R416 caution) ==')
for c in ('a0', 'aL8', 'aL4', 'aL2', 'rot', 'mom', 'zeta'):
    vals = [base[h][c] for h in hs]
    loc = [math.log(vals[i - 1] / vals[i]) / math.log(hs[i - 1] / hs[i]) for i in range(1, len(hs))]
    line = f"  {c:5s} abs " + " ".join(f"{v:.3e}" for v in vals) + \
           "  local exp " + " ".join(f"{e:6.3f}" for e in loc)
    if len(hs) >= 3:
        f = twoterm(hs, vals)
        if f:
            line += f"  | 2-term p={f[0]:.2f} a={f[1]:.5g} b={f[2]:.3g} misfit {f[3]:.1e}"
    print(line)
    print(f"        pure h^4 misfit "
          f"{max(abs(vals[i]/ (vals[0]*(hs[i]/hs[0])**4) - 1) for i in range(len(hs))):.2e}")

print('\n== 2a. zeta: dt^2 contamination and the h^4 part after Richardson ==')
pairs = {}
for tag, r in runs.items():
    if r['box'] == 18 and r['seed'] == 0 and 64.0 in r['T']:
        pairs.setdefault(r['h'], {})[r['dt']] = r
for h in sorted(pairs, reverse=True):
    for t in (16.0, 64.0):
        row = []
        for dt in sorted(pairs[h], reverse=True):
            rr = pairs[h][dt]
            if t in rr['T']:
                row.append((dt, zcomp(rr, t)))
        if len(row) < 1:
            continue
        s = f"  h=1/{1/h:<5.4g} t={t:5g} "
        for dt, (zx, zw) in row:
            s += f" dt=1/{1/dt:<4.0f} zeta={math.hypot(zx,zw)/32:.5e}"
        if len(row) >= 2:
            (d1, (x1, w1)), (d2, (x2, w2)) = row[0], row[1]
            rx = (4 * x2 - x1) / 3; rw = (4 * w2 - w1) / 3
            s += f"  | dt->0: {math.hypot(rx,rw)/32:.5e}"
        print(s)

print('\n== 2b. Wigner rotation: sign-averaged error |theta/(xi_x xi_w) - 1| ==')
print('  run            t      xi        (+,+)-1      (-,-)-1      avg-1       (+,-)-1')
for tag, r in runs.items():
    for t in sorted(r['W']):
        for xi in sorted(r['W'][t], reverse=True):
            pp, mm, pm = r['W'][t][xi][1], r['W'][t][xi][2], r['W'][t][xi][3]
            print(f"  {tag:14s} {t:5g}  {xi:.2e}  {pp-1:+.4e}  {mm-1:+.4e}"
                  f"  {(pp+mm)/2-1:+.4e}  {pm-1:+.4e}")

print('\n== 2a2. zeta: the h-dependent part at fixed dt, from consecutive differences ==')
print('   (the dt^2 term is h independent to 3 figures, so differences in h kill it;')
print('    b is then the h^4 coefficient of each component, and must be constant)')
for t in (64.0, 16.0):
    ks = [h for h in sorted(pairs, reverse=True) if 0.03125 in pairs[h] and t in pairs[h][0.03125]['T']]
    if len(ks) < 3:
        continue
    print(f'  t = {t:g}, dt = 1/32, box 18, seed 0')
    prev = None
    for h in ks:
        zx, zw = zcomp(pairs[h][0.03125], t)
        if prev:
            ph, px_, pw_ = prev
            den = ph ** 4 - h ** 4
            bx = (px_ - zx) / den; bw = (pw_ - zw) / den
            print(f"    1/{1/ph:<5.4g}->1/{1/h:<5.4g}  bx {bx:+.5e}  bw {bw:+.5e}"
                  f"   |b| h^4 at 1/{1/h:.4g} = {math.hypot(bx,bw)*h**4/32:.4e}")
        prev = (h, zx, zw)

print('\n== 2c. Wigner ladder: sign-averaged error at t=64, box 18, seed 0 ==')
for xisel in (3e-4, 1.5e-4, 7.5e-5):
    lad = {}
    for tag, r in runs.items():
        if r['box'] == 18 and r['seed'] == 0 and r['dt'] == 0.03125 and 64.0 in r['W']:
            if xisel in r['W'][64.0]:
                w = r['W'][64.0][xisel]
                lad.setdefault(r['h'], []).append(((w[1] + w[2]) / 2 - 1, tag))
    if not lad:
        continue
    print(f'  xi = {xisel:.3e}')
    ks = sorted(lad, reverse=True)
    for i, h in enumerate(ks):
        v = lad[h][0][0]
        s = f"    h=1/{1/h:<5.4g}  err {v:+.5e}   ({','.join(t for _,t in lad[h])})"
        if i:
            pv = lad[ks[i - 1]][0][0]
            s += f"   ratio {pv/v:7.4f} vs {(ks[i-1]/h)**4:7.4f}"
        print(s)

print('\n== 3. seam monitor |{Kx,Px}/E-1| vs the edge power fraction ==')
print('  run              t     nested(a=0)   seam        {Kx,Pw}/E   edge         rot')
for tag, r in runs.items():
    for t in sorted(r['T']):
        d = r['T'][t]
        print(f"  {tag:14s} {t:5g}  {d['a0']:.4e}  {d['seam']:.3e}  {d['seamw']:.3e}"
              f"  {d['edge']:.3e}  {d['rot']:.3e}")

print('\n== 4. origin-shift control on the origin-free quantities (max |dC/C| at L/4) ==')
for tag, r in runs.items():
    v = [r['T'][t]['ctl'] for t in r['T']]
    print(f"  {tag:14s} max {max(v):.3e}")
