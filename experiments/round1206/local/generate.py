from pathlib import Path
s=Path('../../round1202/edgeclock/clock.cpp').read_text()
s=s.replace('#include <cstdio>','#include <cstdio>\n#include <complex>').replace('m=sqrt((2-2*cos(2*M_PI/5))/8),','')
s=s.replace(' const int n=', ''' int K=atoi(argv[6]),corr=atoi(argv[7]); double W=atof(argv[8]),m=sqrt((2-2*cos(2*K*M_PI/5))/8);
 const int n=''')
s=s[:s.index('  int k=j*n+i;double X')]+'''  int k=j*n+i;double X=(i-n/2)*h,S=gamma*X,T=-gamma*v*X/B;
  double W2=W*W,r=S/W2,F=A*factor*exp(-.5*S*r),F1=-r*F,F2=(r*r-1/W2)*F,F3=(3/W2-r*r)*r*F;
  complex<double> I(0,1),U=exp(-I*m*T),R=exp(2*M_PI*I*(double)j*(double)K/5.);
  complex<double> Z=F*U,V=gamma*(-I*m*F-v*F1)*U;
  if(corr==1)V+=I*(B*F2/(2*gamma*m))*U;
  if(corr==2){
   auto d=I*(T*U-sin(m*T)/m);
   auto dt=m*T*U+sin(m*T);
   Z+=B/(2*m)*F2*d;
   V+=gamma*B/(2*m)*(F2*dt-v*F3*d);
  }
  x[k]=real(R*Z);u[k]=real(R*V);
'''+s[s.index(' }\n auto calc='):]
s=s.replace('l%lround(.25/dt)','l%lround(.125/dt)').replace('cos(2*M_PI*j/5)','cos(2*M_PI*K*j/5)').replace('sin(2*M_PI*j/5)','sin(2*M_PI*K*j/5)').replace('24-abs','2*W-abs')
s=s[:s.index(' fwrite(x.data()')]+'}\n'
Path('local.cpp').write_text(s)
