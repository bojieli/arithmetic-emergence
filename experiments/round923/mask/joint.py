import numpy as np
from pathlib import Path
exec(Path('../../round905/third/score.py').read_text().split("for j in [1,0,2]")[0].replace("d='.' if","d='../../round905/third' if"))
for q,tag in [('m','mixed'),('p','pure')]:
 def dip(r):
  x=np.load(f'{r}forecast_{tag}_200_1.0_0.125.npz')['x']
  return 1e6*(x[1,0,:721]-x[0,0,:721])
 def mono(r):
  path=Path('../../round927/parity')/f'{"mask" if q=="m" else "pure"}{r}_0_0_200_1.0_0.125.npz'
  if r==-10 and q=='m':path=Path('../../round906/scatter/forecast_200_1.0_0.125.npz')
  x=np.load(path)['x']
  return 1e6*(x[1,0,:721]-x[0,0,:721])
 for j in [1,0,2]:
  a=age(0,q,j)-age(0,'l',j)
  errors=[]
  for r in [24,48,80]:
   try:v=age(r,q,j)-age(r,'l',j)-a
   except FileNotFoundError:continue
   b=dip(r)-dip(-10);m=mono(r)-mono(-10)
   for lo in [480,600]:
    y,p,s=[rate(u,lo) for u in [v,b,m]]
    errors.append([y,y-p,y-p-s])
    print(q,[28,36,42][j],r,lo,'actual dipole monopole sum remaining',np.round([y,p,s,p+s,y-p-s],5),'R24 pass' if r==24 else '',y<0 and abs(y-p-s)<.25*abs(p+s) if r==24 else '')
  if len(errors)==6:print('RMS none dipole both',np.mean(np.array(errors)**2,0)**.5)
