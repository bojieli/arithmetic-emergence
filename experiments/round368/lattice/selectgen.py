from carrier import *
from pathlib import Path
e,Z=np.linalg.eigh(H[2])
s=Path('channel.cu').read_text()
pre='__device__ double Fpt(double);\n'
for a in [0,1]:
 z=Z[:,a];d=z@(-v*v/2-Y2);y=z@Y2
 print(a,d,y)
 for nm,vec in [('dq',-2*d*z),('dp',4*m*y*z)]:
  pre+='__constant__ double '+nm+str(a)+'[5]={'+','.join('%.17g'%f for f in vec)+'};\n'
s=s.replace('__global__ void init',pre+'__global__ void init')
i=s.index(' double a=amp*U*sqrt');k=s.index(' b[i]=0;',i)
s=s[:i]+''' int j=x%5;
 double a=U*sqrt(10/m)*dprof[3+j];
 double eta2=U*U*(5/(2*m));
 double scale=amp==2?1.:amp;
 double orig=seed*s+a*cs[z];
 double target=Fpt(orig)+scale*eta2*(amp==2?dq0[j]:dq1[j])*cs[2*z%5];
 double q0=orig;
 if(a!=0) for(int n=0;n<5;n++){
  double h=tanh(q0);q0-=(Fpt(q0)-target)*exp(h+.5*h*h);
 }
 q[i]=qq[i]=q0;p[i]=m*a*sn[z]+scale*eta2*(amp==2?dp0[j]:dp1[j])*sn[2*z%5];v[i]=vv[i]=V(T(q0));
''' +s[k:]
Path('selective.cu').write_text(s)
