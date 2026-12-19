#!/usr/bin/env python3
"""1/r tail test. Prediction, no free parameter: delta<X^2> = -E/(2 pi r) outside an object, so if the
tail is fitted as A/r + c over [r0, 3 r0], then 2*pi*|A| must equal the energy enclosed within r0,
for every r0 outside the object. The ball, whose energy is known, fixes the method."""
import json, os
import numpy as np
for f, lab in (('tl/ball1.0.tail.json', 'R406 ball b=1.0 (total E = 15.756, known)'),
               ('tl/revpin_sparse.tail.json', 'formed object, revised rule, sparse box (rho0=2.5e-5)'),
               ('tl/revpin256.tail.json', 'formed objects, revised rule, crowded box (rho0=1e-4)'),
               ('tl/fzpin256.tail.json', 'formed object, noattr control (rho0=1e-4)')):
    if not os.path.exists(f): continue
    d = json.load(open(f))
    r = np.array(d['r']); p = np.array(d['prof']); E = np.array(d['Eenc']); n = np.array(d['n'])
    rmax = r[-1]
    print('%s' % lab)
    print('   field-level test, no fit, no aperture:  measured = %.4f x predicted (far region, corr %.4f);  whole box corr %.4f' % (
        d['slope_far'], d['corr_far'], d['corr_far']))
    print('   %8s %12s %12s %10s %9s' % ('r0', 'E_enc(<r0)', '2 pi |A|', 'ratio', 'n(r0)/nbar'))
    nbar = d['args']['rho0'] / 0.4156269377774533 if d['args']['ic'] in ('gas', 'cold') else float(np.median(n[-6:]))
    for r0 in (20, 30, 40, 60, 80, 100, 120):
        hi = min(3 * r0, 0.72 * rmax)
        s = (r >= r0) & (r <= hi)
        if s.sum() < 5: continue
        A, c = np.linalg.lstsq(np.vstack([1 / r[s], np.ones(s.sum())]).T, p[s], rcond=None)[0]
        Ee = float(np.interp(r0, r, E))
        print('   %8.0f %12.3f %12.3f %10.3f %9.2f' % (r0, Ee, 2 * np.pi * abs(A), 2 * np.pi * abs(A) / Ee if Ee else np.nan,
                                                       float(np.interp(r0, r, n)) / nbar if nbar else np.nan))
    print()
