"""Analysis of the probe<r>.cu / refprobe<r>.cu runs (tests 0 and 2 of protocol.md).

Column layout of out/p*.dat (122 columns, inherited unchanged from round392/core/core.cu):
  0 = t ; 1..64 = h.u[0..63] (whole-box reductions) ; 65..81 = extra.u[0..16] (box of side 4R+3 recentred on the
  global energy centroid) ; 82 = local energy centroid along w with taper radius L = 2R = 40, 83 = its last update,
  84 = iterations, 85..101 = extra.u[0..16] at that centre ; 102..121 = the same with L = 1.5R = 30.
Used here: col 11 total energy, col 63 energy-weighted sum of dw, col 82 and col 102 the two localised centroids,
cols 69,70 / 89,90 / 109,110 the profile-weighted complex clock amplitude of the packet's own harmonic (harmonic 1
for species 1, harmonic 2 for species 2 -- the two core.cu variants differ exactly in that projection).
Lengths and times are physical in both builds: probe runs at h = 1, refprobe at h = 540/N with a physical box 540.

Test 0.  wbar(t) - wbar(A=0) is fitted with the exact one-dimensional fall  x'' = A_tot/(D-x)^2, x(0)=x0, x'(0)=v0,
         with A_tot, x0, v0 free; a plain quadratic fit biases A_tot high by a few percent once the packet has
         fallen a percent of D.  Phi is the exterior potential of a ball, so grad Phi is harmonic at the packet and
         its spherically-weighted average over the packet equals the central value exactly.  Dilaton off, so the
         prediction is A_tot = A: nothing is fitted that was not predicted.
Test 2.  The clock phase DIFFERENCE between the A and A=0 runs is fitted directly, which cancels the common
         finite-amplitude drift of the prepared packet.  Z = (delta omega / omega) / <Phi> along the measured
         trajectory; predicted Z = 1.
"""
import glob, json, math, sys
import numpy as np

T0, T1 = 20.0, 420.0


def load(n):
    return np.loadtxt('out/%s.dat' % n)


def fall_fit(t, x, D):
    """least squares for x'' = Atot/(D-x)^2 with free x0, v0 (Verlet-integrated forward model)"""
    def model(Atot, x0, v0):
        dt = t[1] - t[0]
        xs = np.empty_like(t); xs[0] = x0
        xx, vv = x0, v0
        for i in range(1, len(t)):
            a = Atot / (D - xx) ** 2
            vv += a * dt
            xx += vv * dt
            xs[i] = xx
        return xs
    # linear in (Atot, x0, v0) to good approximation -> two Gauss-Newton steps from a quadratic seed
    c = np.polyfit(t, x, 2)
    p = np.array([2 * c[0] * D * D, c[2], c[1]])
    for _ in range(6):
        f0 = model(*p)
        J = np.empty((len(t), 3))
        for k in range(3):
            dp = p.copy(); h = max(abs(p[k]) * 1e-4, 1e-8); dp[k] += h
            J[:, k] = (model(*dp) - f0) / h
        p = p + np.linalg.lstsq(J, x - f0, rcond=None)[0]
    f = model(*p)
    return p[0], float(np.abs(x - f).max())


def phase(z, cols):
    return np.unwrap(np.arctan2(z[:, cols[1]], z[:, cols[0]]))


def main():
    g = {}
    for f in sorted(glob.glob('out/p*.json')):
        j = json.loads(open(f).read()); g[j['name']] = j
    ctrl = {}
    for n, j in g.items():
        if j['A'] == 0:
            ctrl[(j['exe'], j['N'], j['dt'])] = n
    rows = []
    for n, j in sorted(g.items()):
        if j['A'] == 0:
            continue
        cn = ctrl.get((j['exe'], j['N'], j['dt']))
        if cn is None:
            continue
        try:
            z, zc = load(n), load(cn)
        except Exception:
            continue
        nn = min(len(z), len(zc)); z, zc = z[:nn], zc[:nn]
        t = z[:, 0]; A, D = j['A'], float(j['D'])
        out = dict(j)
        for tag, col in [('L40', 82), ('L30', 102), ('glob', None)]:
            wb = (z[:, 63] / z[:, 11] - zc[:, 63] / zc[:, 11]) if col is None else (z[:, col] - zc[:, col])
            at, res = fall_fit(t, wb, D if j['pmode'] != 1 else -D)
            c = np.polyfit(t, wb, 2)
            out['Atot_' + tag] = at * (1 if j['pmode'] != 1 else -1)
            out['Aquad_' + tag] = 2 * c[0] * D * D
            out['res_' + tag] = res
            out['disp_' + tag] = float(wb[-1])
        for tag, cols in [('c0', (69, 70)), ('c40', (89, 90)), ('c30', (109, 110))]:
            m = (t >= T0) & (t <= T1)
            dph = phase(z, cols) - phase(zc, cols)
            a = np.polyfit(t[m], dph[m], 1)
            s0 = np.polyfit(t[m], phase(zc, cols)[m], 1)[0]
            # the clock phase runs backwards (atan2 of a +omega rotation), so d omega/omega = -slope/|slope_0|
            out['dw_' + tag] = a[0] / s0      # phase runs backwards: slope_0 < 0
            out['wres_' + tag] = float(np.abs(dph[m] - np.polyval(a, t[m])).max())
        disp = z[:, 82] - zc[:, 82]
        m = (t >= T0) & (t <= T1)
        out['phi_eff'] = float(np.mean(-A / (D - disp[m])))
        for tag in ['c0', 'c40', 'c30']:
            out['Z_' + tag] = out['dw_' + tag] / out['phi_eff']
        rows.append(out)
    return rows


if __name__ == '__main__':
    rows = main()
    print('== test 0 calibration: A_tot from the exact 1/r^2 fall fit (predicted A_tot = A; pm1 predicts -A)')
    h = '%-34s %4s %5s %5s %3s %6s %10s %10s %10s %9s %8s %8s'
    print(h % ('run', 'N', 'A', 'D', 'pm', 'dt', 'A_tot(L40)', 'A_tot(L30)', 'A_tot(glob)',
               'A_tot/A', 'quadfit', 'fitres'))
    for r in sorted(rows, key=lambda r: (r['pmode'], r['D'], r['A'], r['N'], r['dt'], r['exe'])):
        print(h % (r['name'], r['N'], '%.1f' % r['A'], r['D'], r['pmode'], '%.3f' % r['dt'],
                   '%.5f' % r['Atot_L40'], '%.5f' % r['Atot_L30'], '%.5f' % r['Atot_glob'],
                   '%.5f' % (r['Atot_L40'] / r['A']), '%.4f' % (r['Aquad_L40'] / r['A']), '%.1e' % r['res_L40']))
    print()
    print('== test 2 redshift: Z = (delta omega/omega)/<Phi>, predicted 1 (pm1 predicts -1/2, pm2 predicts 2)')
    h2 = '%-34s %4s %5s %5s %3s %6s %12s %12s %9s %9s %9s %8s'
    print(h2 % ('run', 'N', 'A', 'D', 'pm', 'dt', 'dw/w', '<Phi>', 'Z(c0)', 'Z(L40)', 'Z(L30)', 'phres'))
    for r in sorted(rows, key=lambda r: (r['pmode'], r['D'], r['A'], r['N'], r['dt'], r['exe'])):
        print(h2 % (r['name'], r['N'], '%.1f' % r['A'], r['D'], r['pmode'], '%.3f' % r['dt'],
                   '%.6g' % r['dw_c0'], '%.6g' % r['phi_eff'], '%.5f' % r['Z_c0'], '%.5f' % r['Z_c40'],
                   '%.5f' % r['Z_c30'], '%.1e' % r['wres_c0']))
