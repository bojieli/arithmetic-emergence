# round420: summarise grid.cu evolve output (D and P lines) for formation runs.
# Clumping factor C = <rho^2>/<rho>^2 = (int rho^2) * Vol / J^2 ; C = 1 for a uniform charge density.
import sys, re
NAMES=['E','Ekin','Egrad','Epot','J','Vol','S2','S2sq','Q2','Phi','S2r2','Nabove','Xc','S2r','Src',
       'S2sqr2','Qr2','Quad0','Quad2']
def blocks(fn):
    cur=None; out=[]
    for ln in open(fn):
        if ln.startswith('# grid.cu'):
            if cur: out.append(cur)
            cur=dict(hdr=ln.strip(),init='',D=[],P=[])
        elif cur is None: continue
        elif ln.startswith('# noise') or ln.startswith('# radial') or ln.startswith('# ybg'):
            cur['init']+=ln.strip()+' '
        elif ln.startswith('D '):
            f=ln.split()
            if len(f)<22: continue
            d={'t':float(f[1])}
            for i,nm in enumerate(NAMES):
                if 2+i<len(f)-2: d[nm]=float(f[2+i])
            if len(f)==24: d['maxa2']=float(f[-3]); d['minY']=float(f[-2]); d['maxY']=float(f[-1])
            else: d['maxa2']=float(f[-2]); d['minY']=float(f[-1]); d['maxY']=float('nan')
            cur['D'].append(d)
        elif ln.startswith('P '):
            f=ln.split(); d={'t':float(f[1])}
            for tok in f[2:]:
                if '=' in tok:
                    k,v=tok.split('=')
                    d[k]=v if ',' in v else float(v)
            cur['P'].append(d)
    if cur: out.append(cur)
    return out
for fn in sys.argv[1:]:
    for b in blocks(fn):
        if not b['D']: continue
        g=re.search(r'd=(\d+) n=(\d+) h=([0-9.]+) L=([0-9.]+) bc=(\w+)',b['hdr'])
        tag=(g.group(0) if g else '?')
        print('## %s | %s | %s'%(fn,tag,b['init'].strip()))
        D=b['D']; P={p['t']:p for p in b['P']}
        n=len(D); step=max(1,n//14)
        print('   %8s %10s %10s %9s %9s %9s %9s %9s %9s %9s'%('t','E','J','C','maxa2','minY','maxY','Nabove','Jc','wc'))
        for i in list(range(0,n,step))+([n-1] if n>1 else []):
            r=D[i]; C=r['Q2']*r['Vol']/r['J']**2 if r['J'] else 0
            p=P.get(r['t'],{})
            print('   %8.1f %10.6g %10.7g %9.4g %9.3g %9.4f %9.4f %9.4g %9.5g %9.5g'%(
                r['t'],r['E'],r['J'],C,r['maxa2'],r['minY'],r['maxY'],r.get('Nabove',0),
                p.get('Jc',float('nan')),p.get('wc',float('nan'))))
