import numpy as np
from pathlib import Path
p=np.loadtxt('../../round1332/parity/carriers.txt').reshape(8,4,125)
out=[]
for case in [3,4]:
 for i in range(20):
  x,y,u,v=p[case]
  c=(u+1j*v)*np.exp(2j*np.pi*i/100)
  z=np.stack([x,y,c.real,c.imag])
  assert np.max(abs(z@z.T/125-.5*np.eye(4)))<1e-12
  out.append(z)
np.savetxt('carriers.txt',np.array(out).reshape(-1,125),fmt='%.17g')
src=Path('../../round1316/interference')
s=(src/'equilibrium.cu').read_text().replace('modes[8]','modes[40]')
s=s[:s.index('   x[z]=r*')] + '''   for(int c=0;c<5;c++){
    auto &w=modes[5*ell+c];
    x[z+c*L]=r*(-U+A0*w[0][j]+A1*w[2][j]);
    p[z+c*L]=r*(A0*f0*w[1][j]+A1*f1*w[3][j]);
''' +s[s.index('   }\n  }\n }\n double *a,*v;'):]
s=s.replace('modes[ell]', 'modes[5*ell+b]').replace('row[513]','row[13]')
s=s[:s.index('    for(int j=0;j<4;j++)row[5+j]')] + '''    for(int j=0;j<8;j++)row[5+j]=proj[j];
    if(fwrite(row,sizeof(double),13,stdout)!=13)return 3;
''' +s[s.index('   }\n  }\n  if(t==lround(T/dt))'):]
Path('equilibrium.cu').write_text(s)
for name in ['launch.py','fetch.py','jobs.py','monitor.py']:
 s=(src/name).read_text().replace('ae1316','ae1333').replace('ae1313','ae1329').replace(",'estimator.py'",'').replace('>=96','>=24').replace('range(288)','range(600)')
 if name=='jobs.py':
  s=s[:s.index('  for k,s')] + '''  h,d=[(1,.125),(1,.0625),(.5,.0625)][rank%3]
  yield rank,(1,h,d,rank//3,1,84)
''' +s[s.index('if __name__'):]
 Path(name).write_text(s)
