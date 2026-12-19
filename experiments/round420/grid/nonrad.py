# Growth rates of the non-radial moments of a perturbed lump (5a / P6).
# D columns: t E Ekin Egrad Epot J Vol S2 S2sq Q2 Phi S2r2 Nabove Xc S2r Src S2sqr2 Qr2 Quad0 Quad2 maxa2 minY maxY
import sys, re, numpy as np
CN=['t','E','Ekin','Egrad','Epot','J','Vol','S2','S2sq','Q2','Phi','S2r2','Nabove','Xc','S2r','Src',
    'S2sqr2','Qr2','Quad0','Quad2','maxa2','minY','maxY']
def blocks(fn):
    hdr=None; rows=[]
    for ln in open(fn):
        if ln.startswith('# radial init') or ln.startswith('# noise init'):
            if rows: yield hdr,np.array(rows); rows=[]
            hdr=ln.strip()
        elif ln.startswith('D '):
            f=ln.split()[1:]
            if len(f)>=len(CN)-0: rows.append([float(x) for x in f[:len(CN)]])
    if rows: yield hdr,np.array(rows)
def env(t,y):
    """growth rate of the envelope of an oscillating signal, from |y-mean| maxima"""
    y=y-y.mean(); a=np.abs(y)
    n=len(a); k=max(4,n//20)
    # block maxima
    nb=n//k
    tb=np.array([t[i*k:(i+1)*k].mean() for i in range(nb)])
    ab=np.array([a[i*k:(i+1)*k].max() for i in range(nb)])
    m=ab>0
    if m.sum()<4: return 0.0,0.0
    p=np.polyfit(tb[m],np.log(ab[m]),1)
    h=nb//2
    p2=np.polyfit(tb[m][h:],np.log(ab[m][h:]),1) if m[h:].sum()>=3 else p
    return p[0],p2[0]
for fn in sys.argv[1:]:
    for hdr,a in blocks(fn):
        if a.shape[0]<10: continue
        t=a[:,0]; s=''
        pert=re.search(r'pert=(\S+)',hdr); tab=re.search(r'tab=(\S+)',hdr)
        S2=a[:,CN.index('S2')]; r2m=a[:,CN.index('S2r2')]/S2     # mean square radius of <u^2>
        sig={'xc':a[:,CN.index('Xc')]/S2,                        # centroid, length units  (l=1)
             'q0':a[:,CN.index('Quad0')]/(S2*r2m),               # dimensionless l=2 m=0
             'q2':a[:,CN.index('Quad2')]/(S2*r2m)}               # dimensionless l=2 m=2
        for nm in ['xc','q0','q2']:
            y=sig[nm]; r1,r2=env(t,y)
            s+=' %s: lam=%+8.5f late=%+8.5f amp=%.2e |'%(nm,r1,r2,np.abs(y-y.mean()).max())
        dE=(a[:,1].max()-a[:,1].min())/abs(a[0,1])
        print('%-26s %-12s T=%-6.0f%s dE/E=%.1e'%(tab.group(1) if tab else '?',
              pert.group(1) if pert else '-', t[-1], s, dE))
