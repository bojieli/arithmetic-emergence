# R417 part 2b: one universe, three clocks (A: species 1 at rest, B: species 2 at rest, C: species 1 boosted to 0.31).
# Relational laws between the clock phases, with t eliminated, against parameter-free predictions built from the
# isolated rest histories (single-clock universes) and the scalar potential of the other packets.
import numpy as np, sys
from pathlib import Path
from scipy.interpolate import CubicSpline
from readout import load, clock, slope
from radial import profile
HERE = Path(__file__).resolve().parent
name = sys.argv[1] if len(sys.argv) > 1 else 'multi_h2_dt0.25'
h = name.split('_')[1][1:]; dt = name.split('_')[2][2:]
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
U = load(name); pk = U['pk']; t = U['t']; n = len(t)
C = [clock(U, l) for l in range(3)]
iso = {}
for sp in (1, 2):
    R = load(f's{sp}_v0_h{h}_dt{dt}_o4'); c = clock(R, 0); iso[sp] = CubicSpline(c['t'], c['theta'])
kap = [profile(int(p[0]))['kappa'] for p in pk]
# point-particle model of the slow mutual infall and of the external scalar potential at each clock
pos = np.array([[p[1], p[2], p[3]] for p in pk], float); vel = np.array([[0, 0, p[4]] for p in pk], float)
def pot_grad(pos, vel):
    S = np.zeros(3); G = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i == j: continue
            d = pos[i] - pos[j]; g2 = 1 / (1 - vel[j] @ vel[j]); vj = np.linalg.norm(vel[j])
            # field of a uniformly moving 1/r' source: r'^2 = d_perp^2 + gamma^2 d_par^2
            if vj > 0:
                e = vel[j] / vj; dpar = d @ e; r = np.sqrt(d @ d - dpar ** 2 + g2 * dpar ** 2); gr = (d + (g2 - 1) * dpar * e)
            else:
                r = np.linalg.norm(d); gr = d
            S[i] += -kap[j] / r; G[i] += kap[j] * gr / r ** 3
    return S, G
from scipy.signal import savgol_filter
WS = [savgol_filter(c['wc'], 61, 2) for c in C]; WV = [np.gradient(w_, t) for w_ in WS]
def model(infall=True, potential=True, track=False):
    # track=True: longitudinal position and speed of every clock are taken from its measured centre track
    # (an internal observer's ruler measurement); transverse motion always from the point-particle model.
    p = pos.copy(); v = vel.copy(); ds = t[1] - t[0]; sub = 10; tau = np.zeros((n, 3)); x = np.zeros((n, 3, 3)); x[0] = p
    for k in range(1, n):
        acc = np.zeros(3)
        for q in range(sub):
            if track:
                f = q / sub
                for l in range(3):
                    p[l, 2] = (1 - f) * WS[l][k - 1] + f * WS[l][k]; v[l, 2] = (1 - f) * WV[l][k - 1] + f * WV[l][k]
            S, G = pot_grad(p, v); rate = (1 + (S if potential else 0)) * np.sqrt(1 - (v * v).sum(1))
            acc += rate * ds / sub
            if infall: v = v - G * (1 - (v * v).sum(1))[:, None] * ds / sub
            p = p + v * ds / sub
        tau[k] = tau[k - 1] + acc; x[k] = p
    return tau, x
P('# universe', name, ' clocks: A sp1 rest, B sp2 rest, C sp1 v=0.31; separations about 104; T=%g' % t[-1])
P('# initial external potentials at A,B,C:', np.round(pot_grad(pos, vel)[0], 5))
P('# packet integrity: |c| at centre first/last:', ' '.join('%.4f/%.4f' % (c['amp'][0], c['amp'][-1]) for c in C))
P('# C centre speed fit:', '%.5f' % np.polyfit(t, C[2]['wc'], 1)[0])
th = [c['theta'] for c in C]
P('')
P('# (1) relational laws with t eliminated: residual about the best affine map (rad), and slope')
for a, b, lab in ((0, 1, 'theta_B(theta_A)'), (0, 2, 'theta_C(theta_A)'), (1, 2, 'theta_C(theta_B)')):
    s, r = slope(th[a], th[b], slice(None)); P(lab, 'slope %.6f' % s, 'rms residual %.4f rad' % r)
for l, lab in enumerate('ABC'):
    s, r = slope(t, th[l], slice(None)); P(f'theta_{lab}(t)   ', 'slope %.6f' % s, 'rms residual %.4f rad' % r)
P('')
P('# (2) parameter-free predictions theta_i = Theta_species(tau_i), Theta = isolated rest history (single-clock universe, same h, dt)')
P('#     tau_i = int (1+S_ext,i) sqrt(1-v_i^2) dt ; residual of the RELATION theta_b(theta_a) = Theta_b(tau_b(tau_a^-1(Theta_a^-1(theta_a))))')
sps = [int(p[0]) for p in pk]
for lab, kw in (('kinematics only (no potential, no infall)', dict(infall=False, potential=False)),
                ('+ scalar potential of the other clocks', dict(infall=False, potential=True)),
                ('+ potential + point-particle infall', dict(infall=True, potential=True)),
                ('measured longitudinal track, no potential', dict(infall=False, potential=False, track=True)),
                ('measured longitudinal track + potential', dict(infall=False, potential=True, track=True)),
                ('measured longitudinal track + potential + transverse infall', dict(infall=True, potential=True, track=True))):
    tau, x = model(**kw); pred = [iso[sps[l]](tau[:, l]) for l in range(3)]
    P('# model:', lab)
    for a, b, nm in ((0, 1, 'B(A)'), (0, 2, 'C(A)'), (1, 2, 'C(B)')):
        # predicted relation evaluated at the observed theta_a
        rel = CubicSpline(pred[a], pred[b])(th[a]); d = th[b] - rel
        half = slice(n // 2, None); rate = np.polyfit(th[a][half], d[half], 1)[0] / np.polyfit(th[a][half], th[b][half], 1)[0]
        P('  theta_%s: rms %.4f rad, final %+.4f rad, late relative rate error %+.4f pp' % (nm, np.sqrt(np.mean(d ** 2)), d[-1], 100 * rate))
    if kw['infall']: P('  model displacement at end (x,y,w) A,B,C:', np.round(x[-1] - x[0] - vel * t[-1], 2).tolist())
P('')
P('# (3) slopes against kinematic expectations (late half)')
half = slice(n // 2, None)
vC = np.polyfit(t[half], C[2]['wc'][half], 1)[0]
P('C speed late half %.5f ; sqrt(1-vC^2) = %.5f' % (vC, np.sqrt(1 - vC ** 2)))
sCA = slope(th[0], th[2], half)[0]; P('d theta_C/d theta_A = %.5f ; sqrt(1-v^2) = %.5f ; difference %+.3f pp' % (sCA, np.sqrt(1 - .31 ** 2), 100 * (sCA - np.sqrt(1 - .31 ** 2))))
omA = np.polyfit(t[half], iso[1](t[half]), 1)[0]; omB = np.polyfit(t[half], iso[2](t[half]), 1)[0]
sBA = slope(th[0], th[1], half)[0]; P('d theta_B/d theta_A = %.5f ; isolated ratio = %.5f ; difference %+.3f %%' % (sBA, omB / omA, 100 * (sBA / (omB / omA) - 1)))
(HERE / f'{name}.txt').write_text('\n'.join(out) + '\n')
