#define main unused_main
#include "tilt.cpp"
#undef main
// Independent smooth reference continuum and its order h^2 corrector.
Cell lap(const Arr& u,int i,double h,int order){
 Cell ret;
 for(int j=0;j<5;j++){
  auto y=[&](int b){return u[i+b][j]+u[i-b][j];};
  auto z=[&](int b){return u[i+b][j]-u[i-b][j];};
  if(order==1)ret[j]=(.8*z(1)-.2*z(2)+4./105*z(3)-z(4)/280)/h;
  if(order==2)ret[j]=(-205./72*u[i][j]+8./5*y(1)-.2*y(2)+8./315*y(3)-y(4)/560)/(h*h);
  if(order==4)ret[j]=(91./8*u[i][j]-122./15*y(1)+169./60*y(2)-.4*y(3)+7./240*y(4))/pow(h,4);
 }
 return ret;
}
int main(int argc,char**argv){
 int k=atoi(argv[1]),mode=atoi(argv[2]),edge=atoi(argv[3]);
 double h=atof(argv[4]),dt=h/8;int n=lround(320/h),stride=lround(.125/dt);
 State a(n),tmp(n),sum(n),d(n);
 launch(a,k,h,mode,argv[5]);
 Arr flux(n);
 for(int it=0;it<=60*8*stride;it++){
  if(it%stride==0){
   double t=it*dt,z=(mode?V*t:0)/h;
   int base=int(floor(z))-3;double w[8],dw[8];weights(z-base,w,dw);
   printf("%.12g",t);
   for(auto x:{&a.u,&a.z}){
    double qr=0,qi=0;
    for(int i=0;i<8;i++)for(int j=0;j<5;j++){
     double r=w[i]*(*x)[n/2+base+i][j]/5;
     qr+=r*cos(2*M_PI*k*j/5);qi-=r*sin(2*M_PI*k*j/5);
    }
    printf(" %.17g %.17g",qr,qi);
   }
   puts("");
  }
  for(int r=0;r<4;r++){
   State& x=r?tmp:a;
   double wt=dt*(r==0||r==3?1.:2.)/6,alpha=r==2?dt:dt/2;
   for(int i=4;i<n-4;i++){
    Cell f=force(x.u[i]),l=lap(x.u,i,h,2);
    for(int j=0;j<5;j++){
     d.v[i][j]=B*l[j]-f[j];
     d.u[i][j]=x.v[i][j];
    }
   }
   auto exchange=[&](bool initial){
    for(int i=8;i<n-8;i++){
     Cell g=lap(x.u,i,h,1),gv=lap(x.v,i,h,1),ga=lap(d.v,i,h,1),s;
     for(int j=0;j<5;j++)s[j]=initial?g[j]*gv[j]:gv[j]*gv[j]+g[j]*ga[j];
     for(int j=0;j<5;j++)flux[i][j]=g[j]*(2*s[j]-s[(j+1)%5]-s[(j+4)%5])/(8*.8*.8);
    }
   };
   if(edge&&!it&&!r){
    exchange(true);
    for(int i=12;i<n-12;i++)x.p[i]=lap(flux,i,h,1);
   }
   if(edge)exchange(false);
   for(int i=12;i<n-12;i++){
    Cell l=lap(x.z,i,h,2),f=lap(x.u,i,h,4),w,c,extra{};
    if(edge)extra=lap(flux,i,h,1);
    for(int j=0;j<5;j++){
     double v=x.u[i][j];w[j]=v*(2+v);c[j]=(1+v)*x.z[i][j];
    }
    for(int j=0;j<5;j++){
     int b=(j+1)%5,m=(j+4)%5;
     double df=x.z[i][j]*(2*w[j]-w[b]-w[m])/16+(1+x.u[i][j])*(2*c[j]-c[b]-c[m])/8;
     d.z[i][j]=x.p[i][j];d.p[i][j]=B*l[j]-df+B*f[j]/12+extra[j];
    }
   }
   auto add=[&](Arr& y,Arr& z,Arr& out,Arr& mid){
    for(int i=0;i<n;i++)for(int j=0;j<5;j++){
     out[i][j]=(r?out[i][j]:y[i][j])+wt*z[i][j];
     if(r!=3)mid[i][j]=y[i][j]+alpha*z[i][j];
    }
   };
   add(a.u,d.u,sum.u,tmp.u);add(a.v,d.v,sum.v,tmp.v);add(a.z,d.z,sum.z,tmp.z);add(a.p,d.p,sum.p,tmp.p);
  }
  swap(a,sum);
 }
 return 0;
}
