# Compare an object found on the grid with round412's stationary branch at the same charge.
# usage: match.py <d> <J> [<J> ...]        (branch from ref_branch.txt, built by ref.py branch)
import sys, numpy as np
B={}
for ln in open('/public-tools/grid420/ref_branch.txt'):
    if not ln.startswith('BR '): continue
    f=ln.split(); d=int(f[1].split('=')[1])
    q=dict(t.split('=') for t in f[2:] if '=' in t)
    B.setdefault(d,[]).append((float(q['J']),float(q['E']),float(q['w']),float(q['rms']),
                               float(q['umax']),float(q['Y0'])))
for d in B: B[d]=np.array(sorted(B[d]))
if __name__=='__main__':
    d=int(sys.argv[1]); a=B[d]
    print('# d=%d branch: J in [%.4g, %.4g], %d points'%(d,a[0,0],a[-1,0],len(a)))
    print('# %10s %10s %10s %10s %10s %10s'%('J','E','w','rms','umax','Y0'))
    for Js in sys.argv[2:]:
        J=float(Js)
        if J<a[0,0] or J>a[-1,0]: print('  %10.5g   outside the computed branch'%J); continue
        row=[np.interp(J,a[:,0],a[:,k]) for k in range(1,6)]
        print('  %10.5g %10.6g %10.6g %10.5g %10.5g %10.5g'%(J,*row))
