import glob, os, re, sys, numpy as np
from analyze import *
pre = sys.argv[1]   # e.g. s2
groups = {}
for f in sorted(glob.glob('res/%s_*.full.jsonl' % pre)):
    n = os.path.basename(f)[:-11]
    if not done(n): continue
    m_ = re.match(r'%s_(\w+?)_r([\d.e+-]+)_v([\d.]+)_s(\d+)' % pre, n)
    if not m_: continue
    tag, rho, sv, seed = m_.groups()
    groups.setdefault((rho, sv, tag), []).append(summary(n))
print('%-9s %-5s %-8s n | C2s(late)   F25   F40   nl   dSc(late-start)  N2/N2_0  Y0end  Emass0/E' % ('rho0', 'sigv', 'config'))
for (rho, sv, tag), rs in sorted(groups.items(), key=lambda x: (float(x[0][0]), float(x[0][1]), x[0][2])):
    g = lambda k: np.array([r[k] for r in rs])
    dSc = g('Sc') - g('Sc0')
    print('%-9s %-5s %-8s %d | %6.2f+-%4.2f %5.3f %5.3f %5.1f  %6.3f+-%.3f  %6.3f %6.2f  %.3f' % (rho, sv, tag, len(rs), g('C2s').mean(), g('C2s').std(), g('F25').mean(), g('F40').mean(), g('nl').mean(), dSc.mean(), dSc.std(), g('N2f').mean(), g('Y0').mean(), g('Em0').mean()))
