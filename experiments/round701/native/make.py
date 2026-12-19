import numpy as np
from pathlib import Path
s=Path('../../round649/formation/sim.cpp').read_text().replace('round(2/dt)','round(1/dt)')
s=s[:s.index(' if(t%int(round(200')] + '''
 for(int c=0;c<125;c++)for(int k:{10/h,150/h}){
 auto u=x[c],v=y[c];
 float row[]={float(u[k]),float(t?(u[k]-v[k])/dt+.5*dt*A[c][k]:v[k]),float((u[k-2]+8*(u[k+1]-u[k-1])-u[k+2])/(12*h)-u[k]*iv[k])};
 out.write((char*)row,sizeof(row));}
 }
''' +s[s.index(' if(t)for'):]
Path('sim.cpp').write_text(s)
for name in ['npair','nsel']:
 with open('../../round669/rotation/'+name+'_1e-05.bin','rb') as f,open(name+'.bin','wb') as g:
  d=np.fromfile(f,'i',125*31).reshape(125,31)
  w=np.fromfile(f,'d',31)
  print(w)
  assert np.allclose(w[:5],[.5,-.125,-.125,-.125,-.125]) and not w[5:].any()
  d[:,:5].tofile(g)
  np.fromfile(f,'d').reshape(2,125,801).tofile(g)
