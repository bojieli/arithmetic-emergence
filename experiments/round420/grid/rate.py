# Growth rate of the y-nonuniform amplitudes c1, c2 from lift.cu output.
# Model: c_j(t)^2 = A^2 + B^2 exp(2 lam t)  (a non-growing oscillatory part plus one growing mode).
# A is taken as the median of the first quarter of the record; lam is fitted on the window where
# c_j > 3A, and reported together with a direct log-slope fit on the last e-folding.
import sys, re, numpy as np

def blocks(fn):
    cur=None; out=[]
    for ln in open(fn):
        if ln.startswith('# lift.cu'):
            if cur: out.append(cur)
            cur=dict(hdr=ln.strip(),rows=[],init='')
        elif ln.startswith('# init') and cur is not None: cur['init']=ln.strip()
        elif ln.startswith('D ') and cur is not None:
            f=ln.split()
            d={'t':float(f[1])}
            for tok in f[2:]:
                k,v=tok.split('='); d[k]=float(v)
            cur['rows'].append(d)
    if cur: out.append(cur)
    return out

def rate(t,c,cap=1e300):
    n=len(t)
    A=np.median(c[:max(3,n//4)])
    m=(c>3*A)&(c<cap)
    res={}
    if m.sum()>=5:
        y=np.log(np.maximum(c[m]**2-A**2,1e-300))
        p=np.polyfit(t[m],y,1); res['lam']=p[0]/2
        # direct slope on the last 40% of the selected window
        idx=np.where(m)[0]; j=idx[int(len(idx)*0.6):]
        if len(j)>=4:
            p2=np.polyfit(t[j],np.log(c[j]),1); res['lam_late']=p2[0]
    else:
        # no growth: bound the rate from the total change over the record
        res['lam']=np.log(max(c[-1],1e-300)/max(A,1e-300))/(t[-1]-t[0]) if A>0 else 0.0
        res['flat']=1
    res['A']=A; res['cend']=c[-1]; res['nwin']=int(m.sum())
    return res

for fn in sys.argv[1:]:
    for b in blocks(fn):
        if len(b['rows'])<6: continue
        t=np.array([r['t'] for r in b['rows']])
        om=re.search(r'om=([0-9.eE+-]+)',b['init'])
        tab=re.search(r'tab=(\S+)',b['init']); eps=re.search(r'eps=([0-9.eE+-]+)',b['init'])
        n=re.search(r'n=(\d+)',b['hdr']); h=re.search(r'h=([0-9.]+)',b['hdr'])
        hdr='RATE %s n=%s h=%s om=%s eps=%s T=%g'%(tab.group(1) if tab else '?',
            n.group(1),h.group(1),om.group(1) if om else '?',eps.group(1) if eps else '?',t[-1])
        out=[]
        c0=np.array([r['c0'] for r in b['rows']])
        for j in (1,2):
            c=np.array([r['c%d'%j] for r in b['rows']])
            r=rate(t,c,cap=0.02*np.median(c0))   # linear window: y-nonuniform norm < 2% of the y-uniform norm
            out.append('j=%d lam=%.6f%s A=%.4g cend=%.4g nwin=%d'%(
                j,r['lam'],(' lam_late=%.6f'%r['lam_late']) if 'lam_late' in r else '',
                r['A'],r['cend'],r['nwin']))
        E=np.array([r['E'] for r in b['rows']]); J=np.array([r['J'] for r in b['rows']])
        print(hdr,'| '.join(out),'| dE/E=%.2e dJ/J=%.2e'%(
            (E.max()-E.min())/abs(E[0]),(J.max()-J.min())/abs(J[0])))
