import sys, re, glob, numpy as np
from form import blocks
from match import B
print('source D L h init seed/y t J C0 Cmax lateC latePeak2 lateJc/J driftJ')
for path in ['wl_a.txt','wl_b.txt','wl_c.txt','pr_d3well.txt','pr_d4well.txt','pt_long.txt','bg_b3.txt','bg_b3x.txt','bg_b4.txt','bg_low.txt','fm_d4p.txt','fm_d3pconv.txt','pr_orbit.txt']:
 try:data=blocks(path)
 except Exception as exc: print(path,'error',exc);continue
 for ix,b in enumerate(data,1):
  h=b['hdr'];init=b['init'];D=b['D'];P=b['P']
  def val(k,s):return next(iter(re.findall(r'\b'+k+'=([^ ]+)',s)),'-')
  if not D:continue
  d=int(val('d',h))
  if d<3:continue
  t=np.array([r['t'] for r in D]);J=D[0]['J']
  if J==0:continue
  drift=max(abs(r['J']/J-1) for r in D)
  if t[0] or len(set(np.diff(t)))>1 or drift>.01: print(path,'irregular',d,t[0],t[-1],drift);continue
  C=np.array([r['Vol']*r['Q2']/r['J']**2 for r in D]);a=np.array([r['maxa2'] for r in D])
  late=t>=.8*t[-1]
  jc=[p['Jc']/J for p in P if p['t']>=.8*t[-1]]
  print(path.split('.')[0]+str(ix)+('*' if (path,ix) in [('bg_low.txt',4),('bg_b3.txt',5),('bg_b4.txt',5)] else ''),d,val('L',h),val('h',h),val('rho',init) if 'noise' in init else val('tab',init).split('_')[-1][:-4],val('seed',init) if 'noise' in init else val('ybg',init),int(t[-1]),*['%.4g'%v for v in [J,C[0],max(C),np.mean(C[late]),np.mean(a[late]),np.mean(jc) if jc else np.nan]],'%.1g'%drift)
