from pathlib import Path
src=Path('evolve.cpp').read_text()
i=src.index(' cout<<setprecision')
s='''
 auto set_shell=[&](bool broad,double alpha){
  double norm2=0;
  for(int j=1;j<=n;j++){
   double r=h*j;
   a[j]=pulse(r,broad?170:78,broad?220:96,-alpha*r*r/4);
   norm2+=h*norm(a[j]);
  }
  double w=sqrt(.5/norm2),ke=0;
  for(int j=1;j<=n;j++){a[j]*=w;ke+=norm(a[j]-a[j-1])/h;}
  return ke;
 };
 if(inward){
  double want=set_shell(false,1./3200);
  if(inward<0){
   double low=0,high=.002;
   for(int k=0;k<55;k++){
    double split=.5*(low+high);
    if(set_shell(true,-split)<want)low=split;else high=split;
   }
   assert(abs(set_shell(true,-high)-want)<1e-14);
   cerr<<setprecision(16)<<h<<" "<<high<<" "<<want<<endl;
  }
 }
 for(int j=1;j<=n;j++)old[j]=.5*dt*dt*norm(a[j]+b[j])*ir[j];
'''
Path('broad.cpp').write_text(src[:i]+s+src[i:])
