  double s=(tick-start)*dt;
  for(int j=0;j<R;j++){
   double l=x[j?j-1:1][2],q=x[j][2],r=x[j+1][2],dens=x[j][0]*x[j][0]+x[j][1]*x[j][1];
   double weighted=m0*m0*q+2*(m1*m1*x[j][3]+m2*m2*x[j][4]);
   table[j]={m0*q,m0*(r-l)/(2*dx),m0*(j?l-2*q+r+(r-l)/j:6*(r-q))/(dx*dx),-3*a5*dens*weighted};
  }
  for(int it=max(tick-start,lo);it<=hi;it++){
   double t=it*dt,rad=c*(t-s),q0=abs(20-rad)/dx;
   int j0=int(q0);
   ray[it]+=dt*((s==0||tick-start==it)?.5:1.)*(table[j0][0]*(1-(q0-j0))+table[j0+1][0]*(q0-j0));
   if(tick-start==it)continue;
   for(int sign:{-1,1}){
    double low=max(-9.,40+sign*c*s-rad),high=min(9.,40+sign*c*s+rad);
    if(high<=low)continue;
    for(int i=-6;i<6;i++){
     double l=max(low,1.5*i),r=min(high,1.5*(i+1));
     if(r<=l)continue;
     double half=.5*(r-l),mid=.5*(r+l);
     for(auto point:nodes){
      double xi=mid+half*point[0],w=xi-20-sign*c*s;
      double radius=sqrt(max(0.,40*w-400+rad*rad));
      double y=radius/dx;
      int j=int(y);double a=y-j;
      Wave val;
      for(int k=0;k<4;k++)val[k]=(1-a)*table[j][k]+a*table[j+1][k];
      double wt=dt*(s==0?.5:1.)*half*point[1]/(4*c);
      double g1=-8*.04*a3*wt;
      double ratio=radius>0?w/radius:0.;
      auto u=profile(xi);
      for(int k=0;k<nk;k++){
       responses[it][2*k]+=g1*(val[0]*u[k][2]+val[2]*u[k][0]+val[1]*ratio*u[k][1]);
       responses[it][2*k+1]+=wt*val[3]*u[k][0];
      }
     }
    }
   }
  }
  x.swap(xp);
 }
 for(int it=lo;it<=hi;it++){
  double t=dt*it;
  printf("%.14g %.17g",t,4*.04*a3*ray[it]/(c*c));
  auto u=profile(40-c*t);
  for(int k=0;k<nk;k++)printf(" %.17g %.17g %.17g %.17g",.5*u[k][0],-.5*c*u[k][1],responses[it][2*k],responses[it][2*k+1]);
  putchar('\n');
 }
}
