from carrier import *
from pathlib import Path
s=Path('channel.cu').read_text()
pre='__device__ double Fpt(double a);\n'
for name,vec in [('corr0',Y0),('corr2',Y2)]:
 pre+='__constant__ double '+name+'[5]={'+','.join('%.17g'%x for x in vec)+'};\n'
s=s.replace('__global__ void init',pre+'__global__ void init')
start=s.index(' T t=seed*s+')
end=s.index(' b[i]=0;',start)
s=s[:start]+''' s*=seed;
 int j=x%5;
 double vj=dprof[3+j],A=0.;
 if(a!=0){
  // coefficient F(q)_1 equals sum over cosine pairs
  double f0=Fpt(s+a),f1=Fpt(s+a*cs[1]),f2=Fpt(s+a*cs[2]);
  A=fmax(0.,a*((f0-f2)+2*cs[1]*(f1-f2))*.2/(2*vj*vj));
 }
#ifdef LOCAL
 double Y0=0.,Y2=0.;
#else
 double Y0=corr0[j],Y2=corr2[j];
#endif
 double eta2=2*A/(1+sqrt(1+16*A*Y2*Y2/(vj*vj)));
 double t=tanh(s),c=exp(.5*(t+.5*t*t)),z1=2*sqrt(eta2)*vj;
 double goal=Fpt(s)+z1*cs[z]/c+eta2*(Y0+2*Y2*cs[2*z%5]);
 double q0=s+a*cs[z];
 if(a!=0) for(int n=0;n<5;n++){
  double h=tanh(q0);q0-=(Fpt(q0)-goal)*exp(h+.5*h*h);
 }
 q[i]=qq[i]=q0;p[i]=m*(z1*c*sn[z]+4*eta2*Y2*sn[2*z%5]);v[i]=vv[i]=V(T(q0));
''' +s[end:]
Path('dressed.cu').write_text(s)
