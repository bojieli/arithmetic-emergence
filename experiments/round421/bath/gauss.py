"""R421 X5-C (added mid-lane, 2026-12-15, on the coordinator's derivation):
periodic box versus isolated source.

Window-averaged form of the exact identity.  Averaging the equation of motion over a
window W of |W| sites (all 5 counter components) gives

    d^2<q>_W/dt^2 = -<q M F(q)>_W  -  (1/|W|) Sum_W [ M F(q) + G_h q ]

The second term is a pure boundary term (both operators are differences of translations, so
the sum over W telescopes to its edges).  Before the field reaches the edge it is zero and the
window average falls as -T_W t^2/2; once the static field has reached the edge, Gauss's law
makes it cancel the trace term and the window average must STOP falling.  The whole periodic
box has no edge, so it never stops.  Both are measured in the same run.

python3 gauss.py > gauss.txt
"""
import sys
import numpy as np
import lat as LT

L = 4000
h = 1.0
dt = 0.05
T = float(sys.argv[2]) if len(sys.argv) > 2 else 1600.
WID = 60.
RS = [200, 400, 800, 1600]

lt = LT.Lat(L, h)
rng = np.random.default_rng(421)
w2, mode = lt.charge_mode(0.0, 1, which=0)
f = lt.place(0.0, mode, 1.0, phase=0.3)
x = np.arange(L) - L / 2.
f = f * np.exp(-0.5 * (x / WID)**2)[:, None]
f = f / np.sqrt(np.mean(f * f))
eb = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-6   # box-mean energy density
amp = np.sqrt(2 * eb / w2)
q = amp * f
p = np.zeros_like(q)

print(f"L={L} h={h} dt={dt} T={T} gaussian width={WID} box-mean e={eb}")
print(f"lump omega^2={w2:.8f} peak |q|={np.abs(q).max():.5f} rms={np.sqrt(np.mean(q*q)):.6f}")
print("chi of the initial lump =", np.mean(q * lt.M(q)) / np.mean(q * lt.hess_mv(q)))

mid = L // 2
masks = {}
for R in RS:
    m = np.zeros((L, 5))
    m[mid - R:mid + R, :] = 1.
    masks[R] = m
nst = int(round(T / dt))
samp = max(1, nst // 800)

rows = []
a = lt.force(q)
for i in range(nst + 1):
    if i % samp == 0:
        F = q + 0.5 * q * q
        MF = lt.M(F); Gq = lt.G(q)
        row = [i * dt, q.mean(), np.mean(q * MF)]
        for R in RS:
            msk = masks[R]
            n = msk.sum()
            row += [float((q * msk).sum() / n),                      # window mean of q
                    float((q * MF * msk).sum() / n),                 # trace inside
                    float(((MF + Gq) * msk).sum() / n),              # boundary term
                    float((0.5 * (p * p) * msk).sum() / n)]          # kinetic energy inside
        rows.append(row)
    if i == nst:
        break
    p += 0.5 * dt * a; q += dt * p
    a = lt.force(q)
    p += 0.5 * dt * a

A = np.array(rows)
np.savez_compressed('res/gauss_%g.npz'%eb, A=A, RS=RS)
hdr = ['t', 'mq_box', 'trace_box'] + sum([[f'mq_R{R}', f'tr_R{R}', f'bd_R{R}', f'ke_R{R}']
                                          for R in RS], [])
print("columns:", hdr)
print("\n== whole periodic box: <q> must keep falling as -T t^2/2 ==")
Tbar = A[0, 2]
print(f"   trace density T = {Tbar:.6e}   predicted <q>(t) = -T t^2/2")
for i in range(0, len(A), max(1, len(A) // 10)):
    t = A[i, 0]
    print(f"   t={t:7.1f}  <q>_box={A[i,1]:+.6e}  predicted={-Tbar*t*t/2:+.6e}"
          f"  ratio={A[i,1]/(-Tbar*t*t/2) if t>0 else float('nan'):.5f}")

print("\n== windows: must stop at t ~ R ==")
for j, R in enumerate(RS):
    c = 3 + 4 * j
    tr0 = A[0, c + 1]
    print(f"\n   R={R}  trace inside at t=0: {tr0:.6e}   predicted slope -T_R t^2/2")
    print("     t      <q>_R        pred(-T t^2/2)   ratio    boundary/trace   d2<q>/dt2 / (-T_R)")
    for i in range(0, len(A), max(1, len(A) // 16)):
        t = A[i, 0]
        pred = -tr0 * t * t / 2
        bd = A[i, c + 2] / tr0 if tr0 else float('nan')
        if 0 < i < len(A) - 1:
            d2 = (A[i + 1, c] - 2 * A[i, c] + A[i - 1, c]) / (samp * dt)**2
        else:
            d2 = float('nan')
        print(f"   {t:7.1f} {A[i,c]:+.6e} {pred:+.6e} "
              f"{(A[i,c]/pred if t>0 else float('nan')):8.4f} {bd:+10.5f} {d2/(-tr0):10.5f}")
