from pathlib import Path
s=Path('field.cpp').read_text()
s=s.replace('t%(100*stride)==0 && a==0','t%(100*stride)==0')
start=s.index('  if(t%stride==0)')
end=s.index('  for(int j=0;j<5;j++){',start)
s=s[:start]+'''  if(t%(stride/10)==0){
   double A=0,B=0;
   for(int j=0;j<5;j++){
    double phase=-2*M_PI*j*k/5;
    A+=x[j*n+lround(10/h)]*cos(phase)/50;
    B+=x[j*n+lround(10/h)]*sin(phase)/50;
   }
   fwrite(&A,8,1,stdout); fwrite(&B,8,1,stdout);
  }
'''+s[end:]
# energy measure on displacement minus analytic free field, radial derivative, time derivative; graph potential recomputed exactly
s=s.replace('   for(int i=1;i<n-2;i++){','''   auto bg=[&](double R){
    double time=t*dt;
    return .5*a*s*sqrt(M_PI/2)*(erf((time+R-3500)/(sqrt(2.)*s))-erf((time-R-3500)/(sqrt(2.)*s)));
   };
   vector<double> ana(n);
   for(int i=1;i<n;i++)ana[i]=bg(i*h);
   for(int i=1;i<n-2;i++){
    double R=i*h;
    auto restored=[&](int j){
     double x0=x[j*n+i]-ana[i];
     return x0*(2+x0*r[i]);
    };
    double dv=.5*(f(t*dt+R)-f(t*dt-R));
    double grad=(8*(ana[i+1]-ana[i-1])+(i==1?-ana[1]:ana[i-2])-ana[i+2])/(12*h)-r[i]*ana[i];''')
s=s.replace('double e=4*M_PI*h*.2*(.5*(v[p]*v[p]+dr*dr)+.125*u[p]*force[p]);','''dr-=grad;
     double energyV=.125*restored(j)*.125*(2*restored(j)-restored((j+1)%5)-restored((j+4)%5));
     double e=4*M_PI*h*.2*(.5*((v[p]-dv)*(v[p]-dv)+dr*dr)+energyV);''')
Path('fast.cpp').write_text(s)
