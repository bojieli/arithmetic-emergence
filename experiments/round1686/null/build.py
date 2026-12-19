from pathlib import Path
from numpy.polynomial import Polynomial as P
import numpy as np
u=P([0,1]); F=(1-u*u)**6/(12/np.sqrt(11)*(10/11)**5)
H=F*(1-34*u**2+323/3*u**4)
for k in [0,2]:
 p=(H*u**k).integ()
 assert abs(p(1)-p(-1))<1e-11
N=float(1/max(abs(H.deriv()(x.real)) for x in H.deriv(2).roots() if abs(x.imag)<1e-7 and abs(x.real)<1))
print(N)
for f in ['coupling.cu','launch.py','fetch.py','jobs.py']:
 s=(Path('../../round1652/weak')/f).read_text().replace('ae1652','ae1686').replace('ae1651','ae1681')
 if f=='coupling.cu':
  s=s[:s.index('   double N=.479')]+f'''   double N={N},J=1-34*u*u+323./3.*pow(u,4);
   double Q=N*J*P,R=N*(J*V+(-68*u+1292./3.*pow(u,3))*pow(w,6)/D);
   double early[]={{0.,.002,-.002,.02,-.02}},late[]={{0.,0.,0.,0.,0.}};
'''+s[s.index('   double base=x[z]'):]
  s=s.replace('early[c]*P+late[c]*Q','early[c]*Q').replace('early[c]*V+late[c]*R','early[c]*R')
 Path(f).write_text(s)
