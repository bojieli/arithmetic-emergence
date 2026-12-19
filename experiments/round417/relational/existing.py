# R417 part 2a: relational analysis of existing lattice clock trajectories (R395/R397, harvested in round408).
# No time parameter is used in the relational tests; t enters only in the explicitly labelled comparison rows.
import numpy as np, json, sys
from pathlib import Path
from scipy.interpolate import CubicSpline
ROOT = Path(__file__).resolve().parents[2] / 'round408/clocks/legacy'
D395 = {1: ROOT / 'local395.HEL9aR0w', 2: ROOT / 'local395.N7U36336'}
D397 = {1: ROOT / 'matched397.Ozk6Ugt4', 2: ROOT / 'matched397.2SCwRAhe'}

def ph(a, c):
    return -np.unwrap(np.angle(a[:, c] + 1j * a[:, c + 1]))

def load(d, name):
    p = d / (name + '.dat')
    if not p.exists(): return None, None
    return np.loadtxt(p), json.loads((d / (name + '.json')).read_text())

def affine_res(x, y, s=slice(None)):
    c = np.polyfit(x[s], y[s], 1)
    return c[0], np.sqrt(np.mean((y[s] - np.polyval(c, x[s])) ** 2))

def law(theta, B):
    # single-valued relational law B = S(theta); theta must be monotone
    assert np.all(np.diff(theta) > 0), 'clock not monotone'
    return CubicSpline(theta, B)

def compare(th1, B1, th2, B2, lo_frac=0.0):
    S1 = law(th1, B1)
    lo = max(th1[0], th2[0]); hi = min(th1[-1], th2[-1])
    lo = lo + lo_frac * (hi - lo)
    m = (th2 >= lo) & (th2 <= hi)
    d = B2[m] - S1(th2[m])
    ref = B1[(th1 >= lo) & (th1 <= hi)]
    return np.sqrt(np.mean(d ** 2)) / np.std(ref), np.sqrt(np.mean(d ** 2)), np.std(ref)

out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

BCOLS = {'meanfield_centre': 95, 'action_centre': 96, 'aperture_modulus': 99, 'energy_in_R': 87}
P('# E1 clock-clock closure inside one rest trajectory (radians rms about best affine map, full run / late half)')
P('# species amp dt | theta_c vs t | theta_g vs t | theta_2 vs t | theta_g vs theta_c | theta_d vs theta_c | theta_2 vs theta_c | slope theta_2/theta_c')
for sp in (1, 2):
    for amp in (10, 12):
        for dt in (250, 125):
            a, m = load(D395[sp], f'n540_s{sp}_a{amp}_dt{dt}_v0_0')
            if a is None: continue
            t = a[:, 0]; tc = ph(a, 93); tg = ph(a, 89); td = ph(a, 91)
            u2 = a[:, 48] + 1j * a[:, 49]
            t2 = -np.unwrap(np.angle(u2)) if np.min(np.abs(u2[5:])) > 1e-6 else None
            h = slice(len(t) // 2, None)
            row = [sp, amp, dt, '|']
            for (x, y) in ((t, tc), (t, tg), (t, t2), (tc, tg), (tc, td), (tc, t2)):
                if y is None or np.max(np.abs(np.diff(y))) > 3: row += ['nan/nan', '|']; continue
                row += ['%.4f/%.4f' % (affine_res(x, y)[1], affine_res(x, y, h)[1]), '|']
            row += ['%.5f' % affine_res(tc, t2, h)[0] if t2 is not None else 'nan']
            P(*row)

P('')
P('# E2 relational law S_B(theta_c): normalised rms difference between two trajectories, full common range / late half')
P('# kind species amp | B | rel_full rel_late | (abs_late std_late)')
def e2(kind, sp, amp, A, Bt, extra=''):
    a, _ = A; b, _ = Bt
    if a is None or b is None: return
    ta = ph(a, 93); tb = ph(b, 93)
    for name, c in BCOLS.items():
        f = compare(ta, a[:, c], tb, b[:, c]); l = compare(ta, a[:, c], tb, b[:, c], .5)
        P(kind, sp, amp, '|', name, '%.4f %.4f' % (f[0], l[0]), '(%.3e %.3e)' % (l[1], l[2]), extra)
for sp in (1, 2):
    for amp in (10, 12):
        r250 = load(D395[sp], f'n540_s{sp}_a{amp}_dt250_v0_0'); r125 = load(D395[sp], f'n540_s{sp}_a{amp}_dt125_v0_0')
        e2('num_dt_rest', sp, amp, r250, r125)
        r700 = load(D397[sp], f'n700_s{sp}_a{amp}_dt250_v0_0')
        e2('num_h_rest(540->700)', sp, amp, r250, r700)
        for v in (22, 31):
            mv = load(D395[sp], f'n540_s{sp}_a{amp}_dt250_v{v}_3')
            e2(f'move_v{v}', sp, amp, r250, mv, 'speed=%.5f' % mv[1]['speed'] if mv[0] is not None else '')
            mv125 = load(D395[sp], f'n540_s{sp}_a{amp}_dt125_v{v}_3')
            e2(f'num_dt_move_v{v}', sp, amp, mv, mv125)

P('')
P('# E2t the same comparison for the centre mean field with pairings that use t (rest vs moving)')
P('# species amp v | pair by theta | pair by t | pair by t/gamma   (normalised rms, late half of common range)')
for sp in (1, 2):
    for amp in (10, 12):
        a, _ = load(D395[sp], f'n540_s{sp}_a{amp}_dt250_v0_0')
        for v in (22, 31):
            b, m = load(D395[sp], f'n540_s{sp}_a{amp}_dt250_v{v}_3')
            if b is None: continue
            g = 1 / np.sqrt(1 - m['speed'] ** 2); t = a[:, 0]
            S = CubicSpline(t, a[:, 95]); h = slice(len(t) // 2, None); sd = np.std(a[h, 95])
            byt = np.sqrt(np.mean((b[h, 95] - a[h, 95]) ** 2)) / sd
            bytg = np.sqrt(np.mean((b[h, 95] - S(t[h] / g)) ** 2)) / np.std(S(t[h] / g))
            byth = compare(ph(a, 93), a[:, 95], ph(b, 93), b[:, 95], .5)[0]
            P(sp, amp, v, '| %.4f | %.4f | %.4f' % (byth, byt, bytg))

P('')
P('# E4 tick ratio without t-fits of each run separately: slope of theta_mov against theta_rest paired at equal lattice t')
P('# (two different runs; the pairing uses t, which is legitimate only because t is the ephemeris time of both). late half.')
P('# species amp v speed | dtheta_mov/dtheta_rest  sqrt(1-v^2)  diff_pp')
for sp in (1, 2):
    for amp in (10, 12):
        a, _ = load(D395[sp], f'n540_s{sp}_a{amp}_dt250_v0_0')
        for v in (22, 31):
            b, m = load(D395[sp], f'n540_s{sp}_a{amp}_dt250_v{v}_3')
            if b is None: continue
            h = slice(len(a) // 2, None)
            s = affine_res(ph(a, 93), ph(b, 93), h)[0]; pred = np.sqrt(1 - m['speed'] ** 2)
            P(sp, amp, v, '%.5f' % m['speed'], '| %.5f %.5f %.3f' % (s, pred, 100 * (s - pred)))
Path(__file__).with_name('existing.txt').write_text('\n'.join(out) + '\n')
