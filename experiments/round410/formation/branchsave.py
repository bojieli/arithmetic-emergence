#!/usr/bin/env python3
# Continue the R406 branch and SAVE profiles at selected omega/m, in the sol*.npz format form.py reads.
import json, numpy as np
exec(open('branchx.py').read().split('seed = np.load')[0])
seed = np.load('sol1.2.npz')
g = np.vstack([seed['Y'], seed['u']]); g = np.vstack([g, np.gradient(g, seed['r'], axis=1)])
cur = dict(r=seed['r'], sol=g); R = float(seed['r'][-1]); w = float(seed['w'])
targets = [0.80, 0.70, 0.60, 0.50, 0.40]; ti = 0
rows = []
while w / m > 0.37 and ti < len(targets):
    s = solve_at(w, R, cur['r'], cur['sol'])
    if s is None:
        w += 0.001; R = min(R * 1.2, 2000.); continue
    cur = dict(r=s['r'], sol=s['sol'])
    if s['rms'] > 0.25 * R: R = min(R * 1.5, 3000.)
    if ti < len(targets) and s['wm'] <= targets[ti]:
        Y, u, dY, du = np.split(s['sol'], 4)
        np.savez('solw%.2f.npz' % targets[ti], r=s['r'], Y=Y, u=u, w=s['w'], E=s['E'], N=s['N'])
        print('saved solw%.2f.npz  w/m=%.5f N=%.2f E=%.2f rms=%.2f' % (targets[ti], s['wm'], s['N'], s['E'], s['rms']), flush=True)
        rows.append(dict(target=targets[ti], wm=s['wm'], N=s['N'], E=s['E'], rms=s['rms'], bind=s['bind']))
        ti += 1
    w -= 0.0015
json.dump(rows, open('branchsave.json', 'w'))
print('done')
