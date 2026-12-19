import numpy as np
from pathlib import Path
for line in Path('run.sh').read_text().splitlines():
 if not line.startswith('run_case '):continue
 _,l,s,r,j,cut,t,name=line.split()
 if not Path(name+'.bin').exists():continue
 L,S,T=float(l),float(s),float(t)
 D=np.fromfile(name+'.bin').reshape(-1,7)
 k=D[:,:3]*2*np.pi/L
 norm=np.linalg.norm(k,axis=1)
 wt=np.where(norm==0,1.,2.)/L**3
 q=wt*D[:,4]
 high=wt*D[:,6]
 assert len(norm)>100 and abs(D[0,5]-1)<1.e-10 and np.all(np.isfinite(D))
 print(name,'zero ratio',-D[0,4]/(S*S*(T*T+1/12)/2))
 for R in [3,4,5,10]:
  d=S*R; x=norm*d
  V=-4*np.pi*d*np.sinc(x/np.pi)
  G=-4*np.pi*d*(np.sinc(x/np.pi)-np.cos(x))
  Vs=-4*np.pi*d*np.cos(k*d)
  Gs=-4*np.pi*d*d*k*np.sin(k*d)
  print(R,'spherical',round(q@V,8),round(q@G,8),'axes',*np.round(q@Vs,7),*np.round(q@Gs,7),'fast',round(high@V,10),round(high@G,10))
