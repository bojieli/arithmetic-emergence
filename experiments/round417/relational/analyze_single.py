# R417 part 2b: single-clock universes, rest vs exactly boosted packet (sim3d runs made by run_single.sh).
import numpy as np, sys, glob, re
from pathlib import Path
from scipy.interpolate import CubicSpline
from readout import load, clock, slope
from restcheck import readout
HERE = Path(__file__).resolve().parent
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
def line_clock(run, wl, gam):
    # readout on a prescribed worldline w = wl(t)
    from readout import weights
    sp = int(run['pk'][0][0]); wg, m = weights(sp); w = run['w']; t = run['t']
    c = run['Q'][:, 0] @ wg; pc = run['P'][:, 0] @ wg; mf = run['Q'][:, 0].mean(-1)
    u = np.array([m * CubicSpline(w, c[i])(wl[i]) + 1j * CubicSpline(w, pc[i])(wl[i]) / gam for i in range(len(t))])
    mfc = np.array([CubicSpline(w, mf[i])(wl[i]) for i in range(len(t))])
    return -np.unwrap(np.angle(u)), mfc
def exact_clock(run, v, gam):
    return line_clock(run, v * run['t'], gam)
def tracked(run, cm, cr, om, half):
    # R395-style estimator with no nominal speed: Savitzky-Golay smoothed centre track, proper time from its velocity,
    # rest history evaluated at that proper time
    from scipy.signal import savgol_filter
    t = run['t']; ws = savgol_filter(cm['wc'], 61, 2); x = np.gradient(ws, t)
    tau = np.r_[0, np.cumsum(.5 * (np.sqrt(1 - x[1:] ** 2) + np.sqrt(1 - x[:-1] ** 2)) * np.diff(t))]
    vf = np.polyfit(t[half], ws[half], 1)[0]
    th, _ = line_clock(run, ws, 1 / np.sqrt(1 - vf * vf))
    D = th - CubicSpline(t, cr['theta'])(tau)
    return np.polyfit(t[half], D[half], 1)[0] / om, slope(t, th, half)[0] / om - np.sqrt(1 - vf * vf)
def law_diff(th1, B1, th2, B2):
    S = CubicSpline(th1, B1); lo = max(th1[0], th2[0]); hi = min(th1[-1], th2[-1]); m = (th2 >= lo) & (th2 <= hi)
    return np.sqrt(np.mean((B2[m] - S(th2[m])) ** 2)) / np.std(B1[(th1 >= lo) & (th1 <= hi)])
P('# columns: species v h dt order | omega_rest(late) rms_theta_rest_vs_t(rad) | v_fit(late) |',
  'history identity theta_mov(t)-theta_rest(t/gamma) on the exact worldline: rms(rad) final(rad) |',
  'rate error in percentage points on the exact worldline: history  simple |',
  'same on the tracked centre with the fitted speed (no nominal v used): history  simple |',
  't-free law mismatch of centre mean field S(theta): moving vs rest (normalised rms) |',
  'predicted pp for order-2 stencil (linear dispersion estimate)')
rows = {}
for f in sorted(glob.glob(str(HERE / 's*_v0_h*_dt*_o*.out'))):
    nm = Path(f).stem; mm = re.match(r's(\d)_v0_h([\d.]+)_dt([\d.]+)_o(\d)', nm); sp, h, dt, o = int(mm[1]), mm[2], mm[3], int(mm[4])
    R = load(nm); cr = clock(R, 0); t = cr['t']; half = slice(len(t) // 2, None)
    if len(t) != 601: P('#', nm, 'incomplete', len(t)); continue
    om, res = slope(t, cr['theta'], half)
    a = np.load(HERE / f'rest{sp}.npy'); thr = -np.unwrap(np.angle(readout(sp, a[:, 1:26], a[:, 26:])))
    n = min(len(t), len(thr)); crad = (cr['theta'][:n] - thr[:n])
    rows[(sp, h, dt, o)] = dict(om=om, radial_final=crad[-1], radial_rms=np.sqrt(np.mean(crad ** 2)))
    for vs in ('0.31', '0.22'):
        g = HERE / f's{sp}_v{vs}_h{h}_dt{dt}_o{o}.out'
        if not g.exists(): continue
        M = load(g.stem); v = float(vs); gam = 1 / np.sqrt(1 - v * v)
        if len(M['t']) != len(t): P('#', g.stem, 'incomplete', len(M['t'])); continue
        cm = clock(M, 0); vfit = np.polyfit(t[half], cm['wc'][half], 1)[0]
        th, mfc = exact_clock(M, v, gam)
        Sr = CubicSpline(t, cr['theta']); D = th - Sr(t / gam)
        hist = np.polyfit(t[half], D[half], 1)[0] / om
        ratio = slope(t, th, half)[0] / om
        # same with the fitted speed and the tracked centre
        gf = 1 / np.sqrt(1 - vfit ** 2)
        simple_n = ratio - np.sqrt(1 - v * v); simple_f = ratio - np.sqrt(1 - vfit ** 2)
        ld = law_diff(cr['theta'], cr['mean'], th, mfc)
        trk = tracked(M, cm, cr, om, half)
        pred = ''
        if o == 2:
            k = gam * om * v; pred = '%.4f' % (100 * -(float(h) ** 2 / 12) * k ** 2 * gam * v * v / 2)
        P(sp, vs, h, dt, o, '| %.6f %.4f | %.5f | %.5f %+.5f | %+.4f %+.4f | %+.4f %+.4f | %.4f |' % (
            om, res, vfit, np.sqrt(np.mean(D ** 2)), D[-1], 100 * hist, 100 * simple_n, 100 * trk[0], 100 * trk[1], ld), pred)
P('')
P('# control c1: 3D rest clock vs radial integrator (same equations, different discretisation): phase difference')
P('# species h dt order | omega_rest | final(rad) rms(rad) over T=300')
for k, r in sorted(rows.items()):
    P(*k, '| %.6f | %+.5f %.5f' % (r['om'], r['radial_final'], r['radial_rms']))
(HERE / 'single.txt').write_text('\n'.join(out) + '\n')
