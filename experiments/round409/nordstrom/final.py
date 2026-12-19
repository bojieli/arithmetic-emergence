import sys, glob, json, math
sys.argv=["x","1.7940","0.05"]
import analyze, numpy as np
rows={}
for f in sorted(glob.glob('fly_*.dat')):
    try:
        r=analyze.one(f[:-4]); rows[r['name']]=r
    except Exception as e: print("ERR",f,e)
# control lookup: same K, same |b|, same N/dt
def ctrl(r):
    for k,c in rows.items():
        if c.get('srcA')==0 and abs(c['b'])==abs(r['b']) and c['K']==r['K'] and c['N']==r['N'] and c['dt']==r['dt']:
            return c
    return None
print("%-26s %6s %5s %4s %9s %9s %8s %8s %8s %7s %7s %7s %6s"%(
 "name","v0","b","N","alpha","alpha_c","aNord","aNewt","aGR","rNord","rNewt","rGR","ret"))
tab=[]
for n,r in sorted(rows.items()):
    if r.get('srcA')==0 or 'alpha_nordstrom' not in r: continue
    c=ctrl(r); ac=r['alpha']-(c['alpha'] if c else 0.0)
    rr={th: ac/r['alpha_'+th] for th in ('nordstrom','newton','gr')}
    print("%-26s %6.4f %5.0f %4d %9.5f %9.5f %8.5f %8.5f %8.5f %7.4f %7.4f %7.4f %6.3f"%(
      n,r['v0'],r['b'],r['N'],r['alpha'],ac,r['alpha_nordstrom'],r['alpha_newton'],r['alpha_gr'],
      rr['nordstrom'],rr['newton'],rr['gr'],r['retention']))
    tab.append(dict(name=n,v=r['v0'],b=r['b'],N=r['N'],dt=r['dt'],amp=r['amp'],alpha=r['alpha'],
        alpha_ctrl=(c['alpha'] if c else None),alpha_corr=ac,ret=r['retention'],
        aN=r['alpha_nordstrom'],aNw=r['alpha_newton'],aG=r['alpha_gr'],
        rN=rr['nordstrom'],rNw=rr['newton'],rG=rr['gr'],GM=r.get('GM'),
        src_dy=r.get('src_dy'),mov_py=r.get('mov_py'),src_py=r.get('src_py')))
json.dump(tab,open('final.json','w'),indent=1)
# fits on the primary set (b=120, N=700, dt=0.25, amp=1.0, window start >= 1.1 b)
def fit(sel,key):
    x=np.array([t['v']**2 for t in sel]); y=np.array([t[key] for t in sel])
    A=np.polyfit(x,y,1); return A[0],A[1],x,y
for bsel in (80,120):
    sel=[t for t in tab if t['b']==bsel and t['N']==700 and t['dt']==0.25 and t['amp']==1.0]
    sel.sort(key=lambda t:t['v'])
    if len(sel)<3: continue
    print("\n-- b=%d  n=%d  speeds %s"%(bsel,len(sel),["%.3f"%t['v'] for t in sel]))
    for key,lab in (('rN','Nordstrom'),('rNw','Newton'),('rG','GR')):
        s,i,x,y=fit(sel,key)
        print("   %-10s ratio mean %.4f sd %.4f   d(ratio)/d(v^2) = %+.3f"%(lab,y.mean(),y.std(ddof=1),s))
    # pre-registered Lambda = 1 + c v^2  (window-defined)
    lam=np.array([t['alpha_corr']*t['v']**2*abs(t['b'])/(2*t['GM']) for t in sel])
    x=np.array([t['v']**2 for t in sel]); A=np.polyfit(x,lam,1)
    print("   Lambda = %.4f %+.4f v^2   (Nordstrom c=-1, Newton 0, GR +1); Lambda %s"%(A[1],A[0],["%.4f"%v for v in lam]))
