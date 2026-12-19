import numpy as np, sys, re, warnings, glob, collections
warnings.filterwarnings('ignore')
# Boosted-reference spacing ladder: dev = tick*gamma/w_rest - 1 for an exactly boosted rest solution.
# For these runs v is EXACT (the boost parameter), so dev_nom uses it; dev_fit uses the fitted centroid slope
# as a cross-check. Also reports the phase residual, the core energy drift (radiated power) and |A| breathing.
def one(fn, t0, t1):
    f = open(fn); hd = f.readline(); f.close()
    d = np.loadtxt(fn)
    g = dict(re.findall(r'(\w+)=([-\d.eE+]+)', hd))
    w = float(g['w']); vnom = float(g['boost']); h = float(g['h']); dt = float(g['dt'])
    t = d[:, 0]; m = (t >= t0) & (t <= t1)
    if m.sum() < 10: return None
    tc = t[m] - t[m].mean()
    ph = np.unwrap(np.angle(d[:, 14] + 1j * d[:, 15]))
    p = np.polyfit(tc, ph[m], 1); tick = -p[0]; res = (ph[m] - np.polyval(p, tc)).std()
    vfit = np.polyfit(tc, d[m, 2], 1)[0]
    gn = 1 / np.sqrt(1 - vnom ** 2); gf = 1 / np.sqrt(1 - vfit ** 2)
    amp = np.abs(d[m, 14] + 1j * d[m, 15])
    Pw1 = -np.polyfit(tc, d[m, 6], 1)[0]
    return dict(h=h, dt=dt, v=vnom, vfit=vfit, tick=tick, w=w,
                dev=tick * gn / w - 1, dev_fit=tick * gf / w - 1,
                phres=res, brA=amp.std() / amp.mean(), Pw1=Pw1, dvfit=vfit - vnom)
if __name__ == '__main__':
    t0, t1 = float(sys.argv[1]), float(sys.argv[2])
    rows = []
    print('%-34s %6s %8s %5s %12s %12s %10s %9s %10s' %
          ('run', 'h', 'dt', 'v', 'dev(v exact)', 'dev(v fit)', 'phres', 'breathA', 'P_r<60'))
    for fn in sys.argv[3:]:
        o = one(fn, t0, t1)
        if o is None: continue
        rows.append((fn, o))
        print('%-34s %6g %8g %5.2f %12.3e %12.3e %10.2e %9.1e %10.2e' %
              (fn.split('/')[-1][:-4], o['h'], o['dt'], o['v'], o['dev'], o['dev_fit'], o['phres'], o['brA'], o['Pw1']))
    # fitted convergence exponent per (b, v) group, using dev(v exact), h ladder, dt=0.05 only
    grp = collections.defaultdict(list)
    for fn, o in rows:
        mm = re.search(r'B_b([\d.]+)_v([\d.]+)_h', fn.split('/')[-1])
        if mm and 'box' not in fn:
            grp[(mm.group(1), mm.group(2), o['dt'])].append((o['h'], o['dev']))
    print('\n# convergence of |dev| with spacing (dev from the exact boost velocity)')
    for k in sorted(grp):
        pts = sorted(grp[k])
        if len(pts) < 2: continue
        hh = np.array([p[0] for p in pts]); dv = np.array([abs(p[1]) for p in pts])
        s = 'b=%s v=%s dt=%g : ' % k + '  '.join('h=%g %.3e' % (a, b) for a, b in zip(hh, dv))
        if len(pts) >= 2:
            rat = ['%.1f' % (dv[i] / dv[i + 1]) for i in range(len(pts) - 1)]
            e = np.polyfit(np.log(hh), np.log(dv), 1)[0]
            s += '   ratios per halving: ' + ','.join(rat) + '   exponent %.2f' % e
        print(s)
