#include "radial.hpp"
using Wave=array<double,6>;
using Sum=array<double,30>;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=.4*h;
 int n=round(120/h),Y=n/2+1,A=n*Y,V=A*n,start=round(40/dt),stop=start+round(50/dt),detector=round(20/h);
 int origin=round(16/h);
 Source src(h,dt);
 vector<Wave> u(V),p(V);
 vector<Sum> totals(Y);
 auto center=[&](int i){return i>n/2?i-n:(i< -n/2?i+n:i);};
 vector<int> ir(V);vector<double> frac(V);
 #pragma omp parallel for schedule(static)
 for(int z=0;z<n;z++)for(int y=0;y<Y;y++)for(int x=0;x<n;x++){
  int i=x+n*y+A*z;
  double w=h*center(z+detector),r=h*hypot(center(x-origin),y),j=sqrt(sq(center(x))+sq(y)+sq(center(z)));
  u[i][0]=env(r,6)*env(w,3)*cos(w);
  ir[i]=int(j);frac[i]=j-ir[i];
 }
 for(int tick=0;tick<=stop;tick++){
  src.prepare(tick);
  if(tick<start){src.update();continue;}
  #pragma omp parallel for schedule(static)
  for(int z=0;z<n;z++)for(int y=0;y<Y;y++){
   Sum sums={};
   for(int x=0;x<n;x++){
    int i=x+n*y+A*z,xl=i+(x?-1:n-1),xr=i+(x+1<n?1:1-n),yl=i+(y?-n:n),yr=i+(y+1<Y?n:-n);
    int wl=i+(z?-A:V-A),wr=i+(z+1<n?A:A-V);
    int r=ir[i];double a=frac[i];
    Field q;
    for(int k=0;k<5;k++)q[k]=(1-a)*src.q[r][k]+a*src.q[r+1][k];
    double U=u[i][0],density=sq(q[0])+sq(q[1]),weighted=m0*m0*q[2]+2*(m1*m1*q[3]+m2*m2*q[4]);
    double B=((1-a)*src.grad[r]+a*src.grad[r+1])/(r+a>0?r+a:1.);
    double dot=B*(center(x)*(u[xr][0]-u[xl][0])+y*(u[yr][0]-u[yl][0])+center(z)*(u[wr][0]-u[wl][0]))/(2*h);
    double lapB=(1-a)*src.lap[r]+a*src.lap[r+1];
    Wave f={0.,2*a3*lambda*U*q[0]-src.mass[0]*u[i][1],2*a3*lambda*U*q[1]-src.mass[1]*u[i][2],
     2*a3*m0*(q[0]*u[i][1]+q[1]*u[i][2]),-3*a5*U*density*weighted,0.};
    Wave next;
    for(int k=0;k<6;k++){
     double a0=u[i][k];
     double lap=(u[xl][k]+u[xr][k]+u[yl][k]+u[yr][k]+u[wl][k]+u[wr][k]-6*a0)/(h*h);
     if(!k)f[5]=-2*(1+K)*a3*m0*(q[2]*lap+U*lapB+dot);
     double inc=dt*dt*(c2*lap+f[k]);
     next[k]=tick==start?a0+.5*inc:2*a0-p[i][k]+inc;
    }
    if(z==detector&&tick>start){
     for(int mode=0;mode<3;mode++){
      auto add=[&](const Wave&q){return q[0]+g*g*((mode>=1?q[5]:0.)+(mode==2?q[3]+q[4]:0.));};
      double tau=(add(next)-add(p[i]))/(2*dt*c),X=(add(u[xr])-add(u[xl]))/(2*h),D=(add(u[yr])-add(u[yl]))/(2*h),W=(add(u[wr])-add(u[wl]))/(2*h);
      double flux=-tau*W,b=h*center(x-origin);
      if(2*abs(center(x-origin))==n)b=0.;
      double mult=y==0||y+1==Y?1.:2.;
      int j=10*mode;
      sums[j]+=mult*flux;sums[j+1]+=.5*mult*(sq(tau)+sq(W)-sq(X)-sq(D));
      sums[j+2]+=mult*W*X;sums[j+4]-=mult*tau*X;
      sums[j+6]+=mult*flux*b;sums[j+8]+=mult*flux*b*b;sums[j+9]+=mult*flux*sq(h*y);
     }
    }
    p[i]=next;
   }
   if(z==detector)totals[y]=sums;
  }
  double t=(tick-start)*dt;
  if(abs(t-40/c)<=10.1){
   printf("%.7f",t);
   for(int j=0;j<30;j++){
    double s=0.;for(auto&x:totals)s+=x[j];
    printf(" %.17g",s);
   }
   puts("");
  }
  u.swap(p);src.update();
 }
}
