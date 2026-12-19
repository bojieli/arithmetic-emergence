"""Analysis of the wave.cu runs (tests 1 and 3 of protocol.md).

Column layout of out/*.dat: col 0 = t, cols 1..20 = acc[0..19]:
  1 E_full   2 W=sum ehat   3 W*dx   4 W*dy   5 W*dw   6 p_x  7 p_y  8 p_w
  9 W*dx^2  10 W*dw^2  11 sum q^2  12 sum pavg^2  13 sum pavg^2 dx  14 sum pavg^2 dw
  15 W*Phi  16 W*dPhi/dx  17 sum q cos(k dz)  18 sum q sin(k dz)  19 W*dy^2  20 W*dx*dw

PRIMARY bending observable: the transverse acceleration of the beam's energy centroid.  From the eikonal,
  d(k_x)/dt = -omega (2 - beta') dPhi/dx   and   v_gx = dOmega/dk_x = k_x/omega,
so  d^2 xbar/dt^2 = -(2 - beta') <dPhi/dx>, free of omega, of sin(k) and of any dispersion factor.  The response
coefficient is therefore
      C_cent = -(fitted transverse acceleration) / <dPhi/dx measured in the same run>,   predicted 2 - beta'.
A slow massive probe in the same Phi has C = 1 exactly (Newton), so C_cent/1 is d.

SECONDARY: C_px from theta_k = p_x/p_w.  This estimator weights the local transverse wavenumber by
a^2/(1 + 4 Phi) rather than by energy, which correlates with x inside the beam and biases it upward by order
(sperp/b)^2; the width scan (stage bendw) measures that bias.  Reported for completeness.

PRIMARY delay observable: lag(t) = wbar_control(t) - wbar(t), predicted -v_g (2-beta') integral <Phi> dt,
evaluated with the run's own measured <Phi>; also compared with the closed form (2-beta') A ln(4 x1 x2 / b^2).
"""
import glob, json, math, sys
import numpy as np
import symbols

T, EF, W, WX, WY, WZ, PX, PY, PZ, WXX, WZZ, Q2, P2, P2X, P2Z, WP, WGX, QC, QS, WYY, WXZ = range(21)
TFIT = 100.0          # common fit window for every bending run


def load(n):
    return np.loadtxt('out/%s.dat' % n)


def control_for(j):
    """A = 0 run with the same geometry; Phi = 0 makes pmode irrelevant, so pm0 is a valid control for all."""
    base = j['name'].replace('_A%d_' % round(10 * j['A']), '_A0_')
    for cand in [base, base.replace('_pm%d_' % j['pmode'], '_pm0_')]:
        if glob.glob('out/%s.dat' % cand):
            return cand
    return None


def bend_rows():
    out = []
    for f in sorted(glob.glob('out/b_*.json')):
        j = json.loads(open(f).read())
        if j['A'] == 0:
            continue
        c = control_for(j)
        if c is None:
            continue
        z, zc = load(j['name']), load(c)
        n = min(len(z), len(zc)); z, zc = z[:n], zc[:n]
        t = z[:, T]
        m = t <= min(TFIT, t[-1])
        xb = z[:, WX] / z[:, W] - zc[:, WX] / zc[:, W]
        th = z[:, PX] / z[:, PZ] - zc[:, PX] / zc[:, PZ]
        gx = z[:, WGX] / z[:, W]
        gm = float(gx[m].mean())
        # forward model: xbar = x0 + v0 t - C * (double time integral of the run's own <dPhi/dx>).
        # This uses the whole run, tolerates the launch transient through x0, v0, and needs no window choice.
        dt = t[1] - t[0]
        v = np.concatenate([[0], np.cumsum(0.5 * (gx[1:] + gx[:-1])) * dt])
        I2 = np.concatenate([[0], np.cumsum(0.5 * (v[1:] + v[:-1])) * dt])
        M = np.stack([np.ones_like(t), t, -I2], 1)
        sol, *_ = np.linalg.lstsq(M, xb, rcond=None)
        Cfwd = sol[2]
        fres = float(np.abs(xb - M @ sol).max())
        cc = np.polyfit(t[m], xb[m], 2)
        acc = 2 * cc[0]
        sl = np.polyfit(t[m], th[m], 1)[0]
        s = symbols.axis(j['k'])
        pred = 2 - s['beta']
        w0 = math.sqrt(max(z[0, WXX] / z[0, W] - (z[0, WX] / z[0, W]) ** 2, 0))
        w1 = math.sqrt(max(z[n - 1, WXX] / z[n - 1, W] - (z[n - 1, WX] / z[n - 1, W]) ** 2, 0))
        out.append(dict(j, C_cent=-acc / gm, C_fwd=Cfwd, fres=fres, C_px=-sl / gm * 1.0, pred=pred,
                        r_cent=-acc / gm / pred, r_px=-sl / gm / (pred * s['vph'] * j['k'] / math.sin(j['k'])),
                        gx=gm, sb=(j['sperp'] / j['b']) ** 2, w0=w0, w1=w1,
                        res=float(np.abs(xb[m] - np.polyval(cc, t[m])).max()), tfit=float(t[m][-1]),
                        phimean=float((z[:, WP] / z[:, W]).mean())))
    return out


def lag_rows():
    out = []
    for f in sorted(glob.glob('out/s_*.json')):
        j = json.loads(open(f).read())
        if j['A'] == 0:
            continue
        c = control_for(j)
        if c is None:
            continue
        z, zc = load(j['name']), load(c)
        n = min(len(z), len(zc)); z, zc = z[:n], zc[:n]
        t = z[:, T]
        lag = zc[:, WZ] / zc[:, W] - z[:, WZ] / z[:, W]
        lag = lag - lag[0]                       # the launch imposes P = dQ/dt/(1+4Phi), a constant centroid offset
        lagk = zc[:, P2Z] / zc[:, P2] - z[:, P2Z] / z[:, P2]
        lagk = lagk - lagk[0]                    # purely kinetic weight, cross-check
        phi = z[:, WP] / z[:, W]
        s = symbols.axis(j['k'])
        # the exact lattice group-velocity response is  (dv_g/dPhi)/v_g = 2 - 7 beta'  (verified numerically
        # against a finite difference of the symbol: 1.991848 vs 1.991500 at k = 0.2), not 2 - beta'.
        # beta' = M/(G+M) uses the value of the symbol, while the group velocity differentiates it, and
        # M ~ k^8 against G ~ k^2 turns beta' into 4 beta' inside the derivative.
        flag = 2 - 7 * s['beta']
        pl = -s['vg'] * flag * np.concatenate(
            [[0], np.cumsum(0.5 * (phi[1:] + phi[:-1]) * np.diff(t))])
        x1 = abs(j['w0'])
        closed = flag * j['A'] * math.log(4 * x1 * x1 / (j['b'] ** 2))
        # coefficient form: lag / (-vg * integral <Phi> dt)
        I = float(np.trapezoid(phi, t)) if hasattr(np, 'trapezoid') else float(np.trapz(phi, t))
        out.append(dict(j, lag=float(lag[-1]), lagk=float(lagk[-1]), predlag=float(pl[-1]),
                        C_lagk=float(-lagk[-1] / (s['vg'] * I)) if I else float('nan'),
                        phimean=float(phi.mean()),
                        r=float(lag[-1] / pl[-1]) if pl[-1] else float('nan'),
                        closed=closed, r_closed=float(lag[-1] / closed) if closed else float('nan'),
                        C_lag=float(-lag[-1] / (s['vg'] * I)) if I else float('nan'),
                        pred=flag,
                        theta=float(z[-1, PX] / z[-1, PZ] - zc[-1, PX] / zc[-1, PZ]),
                        xdrift=float(z[-1, WX] / z[-1, W] - zc[-1, WX] / zc[-1, W])))
    return out


if __name__ == '__main__':
    print("== test 1 bending.  C_cent = -(transverse centroid acceleration)/<dPhi/dx>, predicted 2-beta'")
    h = '%-46s %7s %5s %4s %3s %6s %5s %4s %4s %7s %8s %8s %8s %8s'
    print(h % ('run', 'k', 'A', 'b', 'pm', 'dt', 'nx', 'nw', 'sp', 'Phi_mean', 'C_fwd', 'pred', 'C_px', 'C_cent'))
    for r in sorted(bend_rows(), key=lambda r: (r['k'], r['b'], r['sperp'], r['pmode'], r['dt'], r['nx'], r['nw'])):
        print(h % (r['name'], '%.4f' % r['k'], '%.1f' % r['A'], r['b'], r['pmode'], '%.3f' % r['dt'],
                   r['nx'], r['nw'], r['sperp'], '%.5f' % r['phimean'], '%.5f' % r['C_fwd'], '%.5f' % r['pred'],
                   '%.5f' % r['C_px'], '%.5f' % r['C_cent']))
    print()
    print("== test 3 delay.  C_lag = lag / (-v_g * integral <Phi> dt), predicted 2-7beta'")
    h2 = '%-42s %7s %5s %4s %3s %6s %5s %4s %9s %9s %7s %9s %7s'
    print(h2 % ('run', 'k', 'A', 'b', 'pm', 'dt', 'nx', 'nw', 'lag', 'pred', 'ratio', 'Phi_mean', 'C_lag'))
    for r in sorted(lag_rows(), key=lambda r: (r['k'], r['pmode'], r['dt'], r['nx'], r['nw'])):
        print(h2 % (r['name'], '%.4f' % r['k'], '%.1f' % r['A'], r['b'], r['pmode'], '%.3f' % r['dt'],
                    r['nx'], r['nw'], '%.5f' % r['lag'], '%.5f' % r['predlag'], '%.4f' % r['r'],
                    '%.5f' % r['phimean'], '%.5f/%.4f' % (r['C_lag'], r['C_lag'] / r['pred'])))
