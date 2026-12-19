# round420 validation table: collect RELDONE lines and do the explicit h^2 and box fits.
import sys, re, numpy as np
rows=[]
for fn in sys.argv[1:]:
    for ln in open(fn):
        if ln.startswith('RELDONE'):
            d=dict(tok.split('=') for tok in ln.split()[1:])
            rows.append({k:(float(v) if k not in('d','n','tail') else int(float(v))) for k,v in d.items()})
if not rows: sys.exit('no RELDONE rows')
print('%-5s %-6s %-6s %-5s  %-14s %-13s'%('tail','h','L','n','E','w'))
for r in sorted(rows,key=lambda r:(r['tail'],r['h'],r['L'])):
    print('%-5d %-6g %-6g %-5d  %-14.9f %-13.9f'%(r['tail'],r['h'],r['L'],r['n'],r['E'],r['w']))
REF=15.7023403; REFW=0.394590499
def fit(xs,ys,p,label):
    x=np.array(xs)**p; y=np.array(ys)
    if len(x)<2: return
    c=np.polyfit(x,y,1 if len(x)<3 else 2)
    print('  %s: %d points, extrapolated %.9f (ref %.9f, diff %+.2e)'%(label,len(x),c[-1],REF,c[-1]-REF))
for tail in sorted(set(r['tail'] for r in rows)):
    sub=[r for r in rows if r['tail']==tail]
    for L in sorted(set(r['L'] for r in sub)):
        g=sorted([r for r in sub if r['L']==L],key=lambda r:-r['h'])
        if len(g)>=2:
            print('tail=%d L=%g spacing scan'%(tail,L))
            fit([r['h'] for r in g],[r['E'] for r in g],2,'E(h->0)')
    for h in sorted(set(r['h'] for r in sub)):
        g=sorted([r for r in sub if r['h']==h],key=lambda r:r['L'])
        if len(g)>=2:
            print('tail=%d h=%g box scan  L=%s'%(tail,h,[r['L'] for r in g]))
            fit([1.0/r['L'] for r in g],[r['E'] for r in g],1,'E(1/L->0)')
