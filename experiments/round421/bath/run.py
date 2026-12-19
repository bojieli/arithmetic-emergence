"""R421 production runner:  python3 run.py <config-name> [more names ...]
Writes res/<name>.json (summary) and res/<name>.npz (time series)."""
import sys, os, json
import numpy as np
import lat as LT
from cfg import configs


def build_group(lt, kind, params, rng):
    """returns a list of (pattern normalized to rms 1, omega) for one bath group."""
    out = []
    L = lt.L
    if kind == 'chgb':
        # several bands of the charge-1 sector at Bloch momentum 0: every such state has
        # period 5 in x, so G annihilates it (chi = 1 exactly) and it puts no power at all
        # in the long-wave sector where the probe lives.
        for b in params:
            w2, mode = lt.charge_mode(0.0, 1, which=b)
            f = lt.place(0.0, mode, 1.0, phase=rng.uniform(0, 2 * np.pi))
            out.append((f, np.sqrt(w2)))
    elif kind == 'chg' or kind == 'nmass':
        for j in params:
            qb = 2 * np.pi * j / L
            if kind == 'chg':
                w2, mode = lt.charge_mode(qb, 1, which=0)
            else:
                w2, mode = lt.charge_mode(qb, 0, which=1)
            f = lt.place(qb, mode, 1.0, phase=rng.uniform(0, 2 * np.pi))
            out.append((f, np.sqrt(w2)))
    elif kind == 'nrad':
        for n in params:
            kap = 2 * np.pi * n / L
            ph = rng.uniform(0, 2 * np.pi)
            f = np.cos(kap * np.arange(L) + ph)[:, None] * np.ones(5)
            f = f / np.sqrt(np.mean(f * f))
            out.append((f, np.sqrt(LT.gsym(kap) / lt.h**2 + LT.msym(kap))))
    elif kind == 'lump':
        n0, wid = params
        qb = 0.0
        w2, mode = lt.charge_mode(qb, 1, which=0)
        f = lt.place(qb, mode, 1.0, phase=rng.uniform(0, 2 * np.pi))
        x = np.arange(L) - L / 2.
        f = f * np.exp(-0.5 * (x / wid)**2)[:, None]
        f = f / np.sqrt(np.mean(f * f))
        out.append((f, np.sqrt(w2)))
    else:
        raise ValueError(kind)
    return out


def build(lt, cfg, rng):
    """initial q (p = 0) with total linear energy density cfg['eb']."""
    q = np.zeros((lt.L, 5))
    bath = cfg['bath']
    if bath is None:
        return q, []
    groups = bath if isinstance(bath, list) else [bath]
    split = cfg.get('split') or [1.0 / len(groups)] * len(groups)
    info = []
    for (kind, params), share in zip(groups, split):
        pats = build_group(lt, kind, params, rng)
        qg = np.zeros_like(q)
        for f, w in pats:
            qg += f
        # patterns within a group need not be energy-orthogonal (two realizations at the same
        # |k| interfere), so normalize the GROUP by its own quadratic energy, measured.
        eg = (np.mean(qg * lt.M(qg)) + np.mean(qg * lt.G(qg))) / 2.
        a = np.sqrt(cfg['eb'] * share / eg) if eg > 0 else 0.0
        q += a * qg
        info.append(dict(kind=kind, params=list(params), share=share, amp=a,
                         nmodes=len(pats), e_group=float(a * a * eg)))
    return q, info


def predicted_chi(lt, q):
    """chi = <q M q>/<q (M+G) q> on the initial data (exact linear prediction)."""
    num = np.mean(q * lt.M(q)); den = np.mean(q * lt.hess_mv(q))
    return num / den if den != 0 else float('nan')


def fit_P(a, J, dt, m, P0):
    """One-parameter fit of the exact driven-oscillator response to a static source:
    s_n = (J/P)(1 - cos(n m theta)) with 2(1-cos theta) = P dt^2 (the velocity-Verlet
    trajectory of a linear mode is exactly this).  Returns (P, relative rms residual)."""
    n = np.arange(len(a))
    best = (None, np.inf)
    for scale in (np.linspace(0.5, 1.5, 801), None):
        if scale is None:
            break
        for f in scale:
            P = P0 * f
            c = 1 - P * dt * dt / 2.
            if not (-1 < c < 1):
                continue
            th = np.arccos(c)
            mdl = (J / P) * (1 - np.cos(n * m * th))
            r = np.sqrt(np.mean((a - mdl)**2))
            if r < best[1]:
                best = (P, r)
    # refine around the best point
    P = best[0]
    for span in (1e-2, 1e-4, 1e-6, 1e-8):
        for f in np.linspace(1 - span, 1 + span, 201):
            Pt = P * f
            c = 1 - Pt * dt * dt / 2.
            th = np.arccos(c)
            mdl = (J / Pt) * (1 - np.cos(n * m * th))
            r = np.sqrt(np.mean((a - mdl)**2))
            if r < best[1]:
                best = (Pt, r)
        P = best[0]
    return best[0], best[1] / max(np.abs(a).max(), 1e-300)


def omega2_est(a, dt, m):
    """omega^2 from the second difference of the probe response sampled every m steps.
    A velocity-Verlet trajectory of a linear mode is exactly cos(n*theta) with
    2(1-cos theta) = omega^2 dt^2, so the strided second-difference estimator returns
    exactly 2(1-cos(m theta))/(m dt)^2 and is inverted here with no residual bias."""
    ts = m * dt
    d2 = (a[2:] - 2 * a[1:-1] + a[:-2]) / ts**2
    est = -np.dot(d2, a[1:-1]) / np.dot(a[1:-1], a[1:-1])
    c = 1 - est * ts * ts / 2.
    if not (-1. < c < 1.):
        return est
    th = np.arccos(c) / m
    return 2 * (1 - np.cos(th)) / dt**2


def one(name, cfg):
    L, h, dt, T = cfg['L'], cfg['h'], cfg['dt'], cfg['T']
    lt = LT.Lat(L, h)
    rng = np.random.default_rng(cfg['seed'])
    q0, info = build(lt, cfg, rng)
    p0 = np.zeros_like(q0)
    nst = int(round(T / dt))
    samp = max(1, nst // 4000)
    res = dict(name=name, cfg={k: (v if not isinstance(v, np.ndarray) else v.tolist())
                               for k, v in cfg.items()}, bath=info)
    res['chi_pred'] = predicted_chi(lt, q0) if cfg['bath'] is not None else None
    e_lin = lt.energy(q0, p0)
    res['e_measured'] = e_lin
    res['e_target'] = cfg['eb']
    out = {}

    # --- static source off / on (same bath realization) ---
    # The source is a constant external acceleration J cos(k x) in the counter-uniform
    # direction; the static response is <s_k> = J/P with P = G_h + M_h + Sigma_bath, so
    # P_meas = J/<s_k> measures exactly the inverse propagator the protocol asks for.
    # J is scaled so that the induced static displacement is cfg['pa'] at every k.
    kap = 2 * np.pi * cfg['probe_n'] / L
    runs = ['off'] if cfg['probe_n'] == 0 else ['off', 'on']
    P_vac = LT.gsym(kap) / h**2 + LT.msym(kap)
    J = cfg['pa'] * P_vac
    cosk = np.cos(kap * np.arange(L))[:, None] * np.ones(5)
    for which in runs:
        q = q0.copy(); p = p0.copy()
        src = J * cosk if which == 'on' else None
        r = LT.evolve(lt, q, p, dt, nst, sample=samp, pin=cfg['pin'],
                      kproj=kap if cfg['probe_n'] else None, src=src)
        out[which] = r
    r = out['off']
    res['E_drift'] = float(r['E'][-1] / r['E0'] - 1) if r['E0'] != 0 else 0.0
    res['sigma_mean'] = float(r['sigma'].mean())
    res['sigma_rms'] = float(r['sigma'].std())
    res['chi_meas'] = float(r['sigma'].mean() / e_lin) if e_lin else float('nan')
    # drift: fit <q> = c0 + c1 t + c2 t^2  -> 2 c2 should equal -sigma_mean
    t = r['t']
    A = np.vstack([np.ones_like(t), t, t * t]).T
    c = np.linalg.lstsq(A, r['mq'], rcond=None)[0]
    res['drift_fit_d2'] = float(2 * c[2])
    res['drift_resid'] = float(np.abs(r['mq'] - A @ c).max())
    res['mq_end'] = float(r['mq'][-1])
    # exactness of the identity
    d2 = (r['mq'][2:] - 2 * r['mq'][1:-1] + r['mq'][:-2]) / (samp * dt)**2
    res['identity_err'] = float(np.abs(d2 + r['sigma'][1:-1]).max() /
                                max(np.abs(r['sigma']).max(), 1e-300))
    if 'on' in out:
        dproj = out['on']['proj'][:, 0] - out['off']['proj'][:, 0]
        kphys = kap / h
        # average over a whole number of free periods of the response, from the start
        per = 2 * np.pi / np.sqrt(P_vac) / (samp * dt)
        nper = max(1, int(len(dproj) / per))
        nn = int(round(nper * per))
        sk = float(np.mean(dproj[:nn]))
        res['n_periods_avg'] = nper
        res['s_k_mean'] = sk
        res['s_k_target'] = cfg['pa']
        res['P_vac'] = float(P_vac)
        res['P_meas'] = float(J / sk) if sk != 0 else float('nan')
        res['k_phys'] = kphys
        res['omega2_vac'] = float(P_vac)
        res['R_meas'] = float(kphys**2 / res['P_meas'])
        res['R_vac'] = float(kphys**2 / P_vac)
        res['m2_implied'] = float(res['P_meas'] - P_vac)
        res['m2_implied_halves'] = [float(J / np.mean(dproj[:nn // 2]) - P_vac),
                                    float(J / np.mean(dproj[nn // 2:nn]) - P_vac)]
        res['omega2_from_osc'] = float(omega2_est(dproj - sk, dt, samp))
        # primary estimator: one-parameter fit over 1, 2 and 4 free periods of the response
        res['m2_windows'] = {}
        for w in (1, 2, 4):
            nfit = min(len(dproj), int(round(w * per)) + 1)
            if nfit < 8:
                continue
            Pf, rr = fit_P(dproj[:nfit], J, dt, samp, P_vac)
            res['m2_windows'][str(w)] = [float(Pf - P_vac), float(rr), int(nfit)]
            if w == 4 or 'P_fit' not in res:
                res['P_fit'] = float(Pf); res['fit_resid_rel'] = float(rr)
                res['m2_fit'] = float(Pf - P_vac); res['R_fit'] = float(kphys**2 / Pf)
                res['nfit'] = int(nfit)
        res['m2_fit_half'] = res['m2_windows'].get('2', [float('nan')])[0]
        res['probe_amp_drift'] = float(np.abs(dproj).max() / max(abs(sk), 1e-300))
        np.savez_compressed(f'res/{name}.npz', t=r['t'], mq=r['mq'], sigma=r['sigma'],
                            E=r['E'], dproj=dproj)
    else:
        np.savez_compressed(f'res/{name}.npz', t=r['t'], mq=r['mq'], sigma=r['sigma'], E=r['E'])
    with open(f'res/{name}.json', 'w') as fh:
        json.dump(res, fh, indent=1, default=float)
    print(name, 'chi_pred', res['chi_pred'], 'chi_meas', res['chi_meas'],
          'R_meas', res.get('R_meas'), 'R_vac', res.get('R_vac'), flush=True)


if __name__ == '__main__':
    os.makedirs('res', exist_ok=True)
    C = configs()
    names = sys.argv[1:]
    if names == ['ALL']:
        names = list(C)
    for nm in names:
        if os.path.exists(f'res/{nm}.json'):
            print('skip', nm, flush=True); continue
        one(nm, C[nm])
