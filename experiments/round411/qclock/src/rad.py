import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
# Radiated power and core-charge loss of a clock, plus tick stability, from an ax .txt log.
# cols: 0 t,1 N,2 zN,3 E,4 zE,5 P,6 Ew1,7 Nw1,8 Pw1,9 zEw1,10 Ew2,11 Nw2,12 Pw2,13 zEw2,14 Ar,15 Ai,16 size,17 zNw1,18 psi2w1
def go(fn, t0, t1):
    f = open(fn); hd = f.readline(); f.close()
    d = np.loadtxt(fn)
    w = float(hd.split(' w=')[1].split()[0]); E0 = float(hd.split(' E=')[1].split()[0])
    t = d[:, 0]; m = (t >= t0) & (t <= t1)
    if m.sum() < 5: return None
    tc = t[m] - t[m].mean()
    def sl(y): return np.polyfit(tc, y[m], 1)[0]
    # power radiated out of the r<60 and r<100 core windows (energy units per unit time)
    dEw1 = sl(d[:, 6]); dEw2 = sl(d[:, 10]); dNw1 = sl(d[:, 7]); dNw2 = sl(d[:, 11])
    dEtot = sl(d[:, 3]); dNtot = sl(d[:, 1])
    ph = np.unwrap(np.angle(d[:, 14] + 1j * d[:, 15]))
    tick = -np.polyfit(tc, ph[m], 1)[0]
    v = sl(d[:, 2]); g = 1 / np.sqrt(1 - v * v)
    sz = d[m, 16].mean(); dsz = sl(d[:, 16])
    return dict(tick=tick, w=w, v=v, dev=tick / w * g - 1, Pw1=-dEw1, Pw2=-dEw2,
                dNw1=dNw1, dNw2=dNw2, dEtot=dEtot, dNtot=dNtot,
                Pw1_rel=-dEw1 / E0, size=sz, dsize=dsz, Ew1=d[m, 6].mean(), Nw1=d[m, 7].mean())
if __name__ == '__main__':
    t0, t1 = float(sys.argv[1]), float(sys.argv[2])
    print('%-44s %9s %10s %11s %11s %11s %11s %10s' % ('run', 'v', 'dev', 'P_r<60', 'P_r<100', 'dN/dt r<60', 'dE_tot/dt', 'd<r2>/dt'))
    for fn in sys.argv[3:]:
        o = go(fn, t0, t1)
        if o is None: continue
        print('%-44s %9.5f %10.2e %11.3e %11.3e %11.3e %11.3e %10.2e' %
              (fn.split('/')[-1][:-4], o['v'], o['dev'], o['Pw1'], o['Pw2'], o['dNw1'], o['dEtot'], o['dsize']))
