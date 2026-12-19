#include "radial.hpp"
using Wave=array<double,6>;
using Sum=array<double,30>;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=.4*h;
 int n=round(120/h),Y=n/2+1,A=n*Y,V=A*n,start=round(40/dt),stop=start+round(50/dt),detector=round(20/h);
 int origin=round(16/h);
 Source src(h,dt);
 vector<Wave> u(V),p(V);
 vector<Sum> totals(Y*n);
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
    int W=center(z),L=-int(round(8/h));
    if(W>=L&&W<=detector&&tick>start){
     double mult=(y==0||y+1==Y?1.:2.);
     double wt=(W==L||W==detector?.5:1.)*mult*h;
     double s=m0*q[2],kappa=(1+K)*a3;
     double D=(u[xr][0]-u[xl][0])/(2*h),E=(u[yr][0]-u[yl][0])/(2*h),H=(u[wr][0]-u[wl][0])/(2*h);
     auto sample=[&](int j,bool lap){
      int r=ir[j];double b=frac[j];
      if(lap)return m0*((1-b)*src.lap[r]+b*src.lap[r+1]);
      return m0*((1-b)*src.q[r][2]+b*src.q[r+1][2]);
     };
     for(int mode=0;mode<2;mode++){
      double alpha=mode?g*g:0.;
      auto add=[&](const Wave&q){return q[0]+alpha*(q[3]+q[4]+q[5]);};
      double X=(add(u[xr])-add(u[xl]))/(2*h);
      double Z=(add(u[wr])-add(u[wl]))/(2*h);
      double Yg=(add(u[yr])-add(u[yl]))/(2*h);
      double tau=(add(next)-add(p[i]))/(2*dt*c);
      int j=mode*15;
      if(W==detector){
       sums[j]+=mult*X*Z;
       sums[j+1]+=.5*mult*(sq(tau)+sq(Z)-sq(X)-sq(Yg));
      }
      if(W==L)sums[j+2]+=mult*X*Z;
      sums[j+3]+=wt*X*(add(p[i])-add(u[i]))/(dt*c2);
      sums[j+4]-=wt*X*(add(next)-add(u[i]))/(dt*c2);
      double coef=-alpha*wt/c2;
      sums[j+5]+=coef*X*f[5];
      sums[j+6]+=coef*X*f[3];
      sums[j+7]+=coef*X*f[4];
      sums[j+8]+=coef*(X-D)*f[5];
      if(mode){
       double div=0,bulk=0,edge=0;
       auto right=[&](int j){return j%n==n-1?j+1-n:j+1;};
       for(int l:{xl,xr,yl,yr,wl,wr}){
        double R=.5*(s+sample(l,false)),F=(u[l][0]-U)/h;
        double Rn=.5*(sample(xr,false)+sample(right(l),false)),Fn=(u[right(l)][0]-u[xr][0])/h;
        div+=R*F/h;
        bulk+=.25*(Rn-R)/h*F*Fn;
        if((l==wl||l==wr)&&(W==L||W==detector)){
         double Dl=(u[right(l)][0]-u[l%n==0?l+n-1:l-1][0])/(2*h);
         edge+=(W==L?-1.:1.)*(l==wr?1.:-1.)*.25*(D+Dl)*R*F;
        }
       }
       double common=2*alpha*kappa/c2;
       sums[j+9]+=common*mult*edge;
       sums[j+10]+=common*wt*bulk;
       sums[j+11]-=common*wt*.5*(sample(xr,true)-m0*lapB)/h*U*u[xr][0];
       sums[j+12]+=common*wt*D*(-f[5]/(2*kappa)-m0*U*lapB-div);
      }
     }
    }
    p[i]=next;
   }
   totals[z*Y+y]=sums;
  }
  double t=(tick-start)*dt;
  if(t>0&&t-40/c<=10.1){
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
