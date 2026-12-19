from pathlib import Path
p=Path('tangent.cu').read_text()
p=p.replace("double f[10]","double f[12]").replace("k<10;k++","k<12;k++").replace("j<10;j++","j<12;j++")
p=p.replace("q.f[9]=g*g;", """q.f[9]=g*g;
  if(c.j==0.){
   double xx=.2*remainder(double(c.bx-x),double(m));
   double yy=.2*min(y,m-y),ww=.2*remainder(double(c.bw-w),double(m));
   double R=sqrt(xx*xx+yy*yy+ww*ww),L=.2*m,S=1.6,C2=1+.04*K;
   if(R>0.){
    double A=erf(R/(sqrt(2.)*S))/(4*pi*R);
    double P=(A-.22578495944075763/L+(R*R+3*S*S)/(6*L*L*L))/C2;
    double G=xx*((A-sqrt(2./pi)*exp(-.5*R*R/(S*S))/(4*pi*S))/(R*R)-1/(3*L*L*L))/C2;
    q.f[10]=J*2*P*G;q.f[11]=q.f[10]*cos(X);
   }
  }""")
p=p.replace('<<" 0 0 "<<s.f[0]*.008;', '<<" "<<s.f[10]/s.f[0]<<" "<<s.f[11]/s.f[1]<<" "<<s.f[0]*.008;')
assert p.count('q.f[10]')==2 and p.count('s.f[10]')==1
Path('bands.cu').write_text(p)
