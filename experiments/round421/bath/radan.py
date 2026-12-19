"""R421 analysis of the 3D radial continuum runs (mass2.cpp, round405's solver + two extra
columns: the ball average of rho-1 inside each detector radius, and the enclosed trace).
Columns: t r E D Q_amp S*xd/rho S*xt/rho S*xd r*pr ballavg(rho-1) trace_enclosed
python3 radan.py > radan.txt"""
import numpy as np

RUNS = {'A': 'packet, h=.25 dt=.05', 'B': 'packet + neutral wave shell (a=.02,k=.3,r0=120,w=25)',
        'C': 'wave shell only, no packet', 'D': 'packet, h=.5 dt=.1',
        'E': 'packet, h=.125 dt=.025', 'F': 'packet species 2, h=.25 dt=.05',
        'G': 'packet, h=.25 dt=.025'}
D = {}
for k in RUNS:
    a = np.loadtxt(f'rad/{k}.dat')
    D[k] = {r: a[np.abs(a[:, 1] - r) < 1e-6] for r in (80., 120., 160.)}

print("== X5-C in 3D: does the ball average of rho stop falling at the light-crossing time? ==")
print("   prediction (coordinator's derivation): d2/dt2 <rho-1>_ball = tr/(4 pi R^3/3) for t < R,")
print("   where tr is the enclosed trace; then Gauss's law cancels the source and it STOPS.")
for k in ('A', 'D', 'E', 'F', 'G'):
    print(f"\n   run {k}: {RUNS[k]}")
    for R in (80., 120., 160.):
        a = D[k][R]
        t, bal, tr, E = a[:, 0], a[:, 9], a[:, 10], a[:, 2]
        b0 = bal[0]
        # time-averaged enclosed trace over the first light-crossing time
        sel = t <= R
        trbar = tr[sel].mean()
        pred = 3 * trbar / (4 * np.pi * R**3) * t**2 / 2 * 4 * np.pi / 3
        pred = trbar / (4 * np.pi * R**3 / 3) * t**2 / 2
        print(f"     R={R:5.0f}  E_encl={E[0]:.4f}  <tr>_{{t<R}}={trbar:.4f}"
              f"  plateau predicted {trbar/(4*np.pi*R**3/3)*R*R/2:+.4e}")
        print("        t/R :", "  ".join(f"{x:8.2f}" for x in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0)))
        row, prd, acc = [], [], []
        for frac in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0):
            i = np.argmin(np.abs(t - frac * R))
            row.append(bal[i] - b0)
            prd.append(trbar / (4 * np.pi * R**3 / 3) * min(t[i], R)**2 / 2)
            j = max(1, min(i, len(t) - 2))
            dts = t[1] - t[0]
            d2 = (bal[j + 1] - 2 * bal[j] + bal[j - 1]) / dts**2
            acc.append(d2 / (trbar / (4 * np.pi * R**3 / 3)))
        print("        d<rho>:", "  ".join(f"{x:+8.2e}" for x in row))
        print("        pred  :", "  ".join(f"{x:+8.2e}" for x in prd))
        print("        ratio :", "  ".join(f"{(r/p if p else np.nan):8.3f}" for r, p in zip(row, prd)))
        print("        accel/pred (1 = still falling, 0 = stopped):",
              "  ".join(f"{x:7.3f}" for x in acc))

print("\n== X3 in 3D: does a confined neutral wave train add to the active charge? ==")
print("   enclosed energy and enclosed trace, time-averaged over windows")
for R in (120., 160.):
    print(f"\n   R={R:.0f}")
    print("   run  window      <E_encl>     <tr_encl>    -<tr>/<E>")
    out = {}
    for k in ('A', 'B', 'C'):
        a = D[k][R]
        t, tr, E = a[:, 0], a[:, 10], a[:, 2]
        for lo, hi in ((0, 100), (100, 300), (300, 640)):
            s = (t >= lo) & (t < hi)
            print(f"   {k}   {lo:4.0f}-{hi:<4.0f}  {E[s].mean():+.6f}  {tr[s].mean():+.6f}"
                  f"   {-tr[s].mean()/E[s].mean():.6f}")
            out[(k, lo)] = (E[s].mean(), tr[s].mean())
        print()
    for lo in (0, 100, 300):
        dE = out[('B', lo)][0] - out[('A', lo)][0]
        dQ = -(out[('B', lo)][1] - out[('A', lo)][1])
        print(f"   B-A, window from {lo}: dE={dE:+.6f}  dQ={dQ:+.6f}  dQ/dE={dQ/dE if dE else np.nan:+.5f}"
              f"   (continuum prediction 0, general relativity 1)")
    for lo in (0, 100, 300):
        E0, t0 = out[('C', lo)]
        print(f"   C (wave only), window from {lo}: E={E0:+.6f}  Q=-tr={-t0:+.6f}  Q/E={-t0/E0:+.6f}")

print("\n== far-field tail coefficient 4 pi r (1-rho) at r=160 ==")
for k in ('A', 'B', 'C'):
    a = D[k][160.]
    t, Q = a[:, 0], a[:, 4]
    print(f"   {k}: " + "  ".join(f"t={tt:.0f}:{Q[np.argmin(np.abs(t-tt))]:+.4f}"
                                  for tt in (100, 200, 300, 400, 500, 640)))
