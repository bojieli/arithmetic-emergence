from pathlib import Path
s=Path('parent.cpp').read_text()
s=s.replace('double Amp=atof(argv[3]);','double Amp=atof(argv[3])*sqrt(.3006716653840582);')
s=s.replace('vector<double>br(R+1),lap(R+1);','vector<Source> br(R+1),glap(R+1);')
s=s.replace('0.,a2*2*K*(1-cos(2*M_PI/5)),a2*2*K*(1-cos(4*M_PI/5))','0.,0.,0.')
a=s.index('  for(int j=0;j<R;j++){');b=s.index('  if(tick<start)',a)
s=s[:a]+'''  for(int j=0;j<R;j++){
   double density=x[j][0]*x[j][0]+x[j][1]*x[j][1];
   double corr=0.;
   for(int k=0;k<4;k++){
    double l=x[j?j-1:1][k],u=x[j][k],r=x[j+1][k];
    double lap=(j?l-2*u+r+(r-l)/j:6*(r-u))/(dx*dx),grad=(r-l)/(2*dx);
    glap[j][k]=lap;br[j][k]=grad;
    if(k<2)corr+=u*lap+.5*grad*grad;
    double F=k<2?0.:a3*(.5*lambda*density-(k==2?(1+K)*corr:0.));
    double inc=dt*dt*(c*c*lap-mass[k]*u+F);
    xp[j][k]=tick==0?u+.5*inc-(k==1?omega*dt*x[j][0]:0.):2*u-xp[j][k]+inc;
   }
  }
'''+s[b:]
s=s.replace('a3/a2*m0*','a3/a2*')
s=s.replace('  for(int j=0;j<edge;j++){','  #pragma omp parallel for schedule(static)\n  for(int j=0;j<edge;j++){')
a=s.index('    Source q;');b=s.index('     double inc=.25*c*c*lap',a)
s=s[:a]+'''    Source q,B,G;
    for(int k=0;k<4;k++){
      q[k]=(1-a)*x[r][k]+a*x[r+1][k];
      B[k]=(1-a)*glap[r][k]+a*glap[r+1][k];
      G[k]=r+a>0?((1-a)*br[r][k]+a*br[r+1][k])/(r+a):0.;
    }
    double u=analytic[w];
    double lapU=(analytic[w+1]-2*u+analytic[w-1])/(dx*dx);
    double dU=(analytic[w+1]-analytic[w-1])/(2*dx);
    auto D=[&](int k){return q[k]*lapU+u*B[k]+dU*G[k]*(w-edge);};
    Wave force={2*a3*(lambda*u*q[0]-(1+K)*D(0))-mass[0]*y[i][0],2*a3*(lambda*u*q[1]-(1+K)*D(1))-mass[1]*y[i][1],0.,-2*a3*(1+K)*D(3),-2*a3*(1+K)*D(2)};
    for(int k=0;k<5;k++){
     double f=y[i][k],above=y[i+W][k];
     double lap=y[i-1][k]+y[i+1][k]-2*f;
     if(j){
      double below=y[i-W][k];
      lap+=above+below-2*f+radial*(above-below);
     }else lap+=4*(above-f);
     if(k<2){
      double cross=G[k]*((w-edge)*(y[i+1][k]-y[i-1][k])+(j?j*(above-y[i-W][k]):0.))/(2*dx);
      force[2]+=a3*(lambda*q[k]*f-(1+K)*(q[k]*lap/(dx*dx)+f*B[k]+cross));
     }
'''+s[b:]
Path('weak.cpp').write_text(s)
