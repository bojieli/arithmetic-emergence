from pathlib import Path
from derive import *
s=Path('parent.cu').read_text()
s=s.replace('gamma0=.032;','gamma0=.032;\nconstexpr double Kx=KAXIS/(d*d),Hx=1+K0-Kx;')
s=s.replace('return C*.5*a[i]-K*s-H*t;', '''double correction=0.;
 for(int j:{1,-1})correction+=a[point(x+j,y,w)]-a[point(x+5*j,y,w)];
 return C*.5*a[i]-K*s-H*t+(K-Kx)*correction;'''.replace('for(int j:{1,-1})','for(int j=-1;j<=1;j+=2)'))
s=s.replace('  double weight=k<2?.8*K:.2*K;','')
s=s.replace('   unsigned l=neighbor(i,x,y,w,axis,j);','   const double K=axis==0?Kx:K0/(d*d);double weight=k<2?.8*K:.2*K;\n   unsigned l=neighbor(i,x,y,w,axis,j);')
a=s.index('   if(axis==1){');b=s.index('   double mu=',a)
s=s[:a]+s[b:]
s=s.replace('  double2 r=u[neighbor(i,x,y,w,axis,5)]','  const double H=axis==0?Hx:1+K0-K;\n  double2 r=u[neighbor(i,x,y,w,axis,5)]')
Path('model.cu').write_text(s)
for idx,which in enumerate(('matched','untuned'),1):
 Kx,cell,eigen,mh=linear(which)
 s=Path('original.cpp').read_text()
 s=s.replace('lambda=.21591825714206947,omega=.4646722054806382;',f'lambda={eigen:.17g},omega=sqrt(1.0000092692679048*lambda),Kx={Kx:.17g};')
 a=s.index(' double m0=');b=s.index(' int ref=',a)
 s=s[:a]+f' double m0={mh[0]:.17g},m1=0.,m2={mh[2]:.17g};\n'+s[b:]
 s=s.replace('a2*2*K*(1-cos','a2*2*Kx*(1-cos')
 Path(f'mesh{idx}.cpp').write_text(s)
