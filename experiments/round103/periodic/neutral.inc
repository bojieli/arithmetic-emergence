  int jminus=5*((w+c.n-1)%c.n*m*m+j);
  double sign=(x+y+w)%2?-1.:1.;
  double bu=sign*B[t+1],bp=sign*B[t];
  double um=0,pm=0,du=0,dp=0,all=0,ur=0,ui=0,pr=0,pi0=0,dr=0,di=0,hr=0,hi=0;
  #pragma unroll
  for(int k=0;k<5;k++){
    double U=u[a+k]-bu,P=p[a+k]-bp;
    double D=u[b+k]-u[jminus+k],E=p[b+k]-p[jminus+k];
    all+=U*E-P*D;um+=U;pm+=P;du+=D;dp+=E;
    double cc=cos(2*pi*k/5),ss=sin(2*pi*k/5);
    ur+=U*cc;ui+=U*ss;pr+=P*cc;pi0+=P*ss;
    dr+=D*cc;di+=D*ss;hr+=E*cc;hi+=E*ss;
  }
  double neutral=.2*(um*dp-pm*du)/(4*dt);
  double first=.4*(ur*hr+ui*hi-pr*dr-pi0*di)/(4*dt);
  s.v[6]+=all/(4*dt);s.v[7]+=neutral;s.v[8]+=first;
  if(dx*dx+dy*dy<=95*95){s.v[9]+=neutral;s.v[10]+=first;}
