#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
struct C{
 double x,y;
 C operator+(C b)const{return{x+b.x,y+b.y};}
 C operator-(C b)const{return{x-b.x,y-b.y};}
 C operator*(double s)const{return{x*s,y*s};}
 C operator*(C b)const{return{x*b.x-y*b.y,x*b.y+y*b.x};}
 double s()const{return x*x+y*y;}
 double dot(C b)const{return x*b.x+y*b.y;}
 C conj()const{return{x,-y};}
};
int main(int argc,char**argv){
 int n=atoi(argv[1]),sub=atoi(argv[2]),L=atoi(argv[3]),r=atoi(argv[4]),s=atoi(argv[5]),diag=atoi(argv[6]);
 double seed=atof(argv[7]),A=atof(argv[8]),seedphase=atof(argv[9]),separation=atof(argv[10]);
 int mask=atoi(argv[11]),R=L*n,p=12*n*n,m=n*n*sub,S=(2*R+1)*p,offset=diag?n/2:0;
 double dt=1./m,h=1./n,ds=h*h,k=diag?.75:1.,alpha=.1;
 vector<C> u(S),prev(S),next(S),basis(p);
 for(int j=0;j<p;j++)basis[j]={cos(2*M_PI*j/p),sin(2*M_PI*j/p)};
 for(int z:{0,r,s,r+s}){
   double v=(z==0?atof(argv[14]):z==r?atof(argv[15]):atof(argv[16])),a=z==0?seed:z==r?A:atof(argv[17]);
   if((z==r+s&&mask!=4)||!a||(z==r&&!(mask&1))||(z==s&&!(mask&2)))continue;
   if(mask==4)v=atof(argv[16]);
   double w=sqrt(1+3*alpha-2*alpha*log(a)+k*pow(2*sin(M_PI*z/p)/ds,2)),g=1/sqrt(1-v*v);
   for(int i=1;i<2*R;i++){
     double d=(i-R)*h+(mask==4?6.:v*separation),amp=a*exp(-.5*alpha*g*g*d*d);
     double phi=-w*g*v*d+(z==0?seedphase:0);
     C y{amp*cos(phi),amp*sin(phi)},yt=y*C{alpha*g*g*v*d,w*g};
     for(int j=0;j<p;j++){
        int l=i*p+j;C f=basis[((j-offset*(i-R))*z%p+p)%p];
        u[l]=u[l]+y*f;prev[l]=prev[l]+yt*f;
     }
   }
 }
 auto spatial=[&](int i,int j){int l=p*i+j;
   return (u[l+p+offset-(j+offset>=p?p:0)]+u[l-p-offset+(j<offset?p:0)]-u[l]*2)*(n*n)
         +(u[l+1-(j==p-1?p:0)]+u[l-1+(j==0?p:0)]-u[l]*2)*(k*n*n*n*n);
 };
 auto force=[](double x){return 1.2-.1*log(max(x,1.e-100));};
 for(int i=1;i<2*R;i++)for(int j=0;j<p;j++){
    int l=i*p+j;
    prev[l]=u[l]-prev[l]*dt+(spatial(i,j)-u[l]*force(u[l].s()))*(.5*dt*dt);
 }
 int duration=atoi(argv[12]);

 double C5=k*pow(2*n*n*sin(M_PI*(r+s)/p),2);
 for(int t=0;t<=m*duration;t++){
   for(int i=1;i<2*R;i++)for(int j=0;j<p;j++){
     int l=i*p+j;
     next[l]=u[l]*2-prev[l]+(spatial(i,j)-u[l]*force(u[l].s()))*(dt*dt);
   }
   if(t==m*duration)break;
   prev.swap(u);u.swap(next);
 }
 const int B=260*n;
 using V=vector<C>;
 V x(2*B+1),vel(x),y(x),vy(x),xl(x),yl(x),xn(x),yn(x);
 double all=0,I=0,center=0;
 C pair{};
 for(int i=1;i<2*R;i++){
   int b=i-R+B;
   for(int j=0;j<p;j++){
     int l=i*p+j;
     C w=basis[(-(j-offset*(i-R))*(r+s)%p+p)%p]*(1./p);
     x[b]=x[b]+u[l]*w;
     vel[b]=vel[b]+(next[l]-prev[l])*w*(.5/dt);
     all+=u[l].s()/p;
   }
   I+=x[b].s();center+=x[b].s()*(i-R)*h;
   pair=pair+x[b].conj()*x[b-1];
 }
 center/=I;
 double K=atan2(pair.y,pair.x)/h,a=.02,g=1,om=0;
 for(int i=0;i<20;i++){
   om=sqrt(C5+1.3-.2*log(a));
   g=sqrt(1+K*K/(om*om));a=sqrt(I*h*g*sqrt(alpha/M_PI));
 }
 double v=K/(om*g);
 printf("%.15g %.15g %.15g %.15g %.15g\n",I/all,K,v,a,center);
 auto acc=[&](const V& q,int i){
    return (q[i+1]+q[i-1]-q[i]*2)*(n*n)-q[i]*(C5+force(q[i].s()));
 };
 for(int i=1;i<2*B;i++){
   double d=(i-B)*h-center;
   y[i]=C{cos(K*d),-sin(K*d)}*(a*exp(-.05*g*g*d*d));
   vy[i]=y[i]*C{.1*g*g*v*d,om*g};
 }
 auto start=[&](V& last,const V& q,const V& qt){
   for(int i=1;i<2*B;i++)last[i]=q[i]-qt[i]*dt+acc(q,i)*(.5*dt*dt);
 };
 start(xl,x,vel);start(yl,y,vy);
 auto measure=[&](const V& q,const V& last,const V& out){
   double P=0,Q=0,E=0,X=0,X2=0,core=0,amp=0,G=0; C corr{};
   for(int i=1;i<2*B;i++){
     double z=(i-B)*h,b=q[i].s();C qt=(out[i]-last[i])*(.5/dt);
     P+=b;Q+=(q[i].conj()*qt).y;X+=z*b;X2+=z*z*b;
     E+=.5*(qt.s()-q[i].dot(acc(q,i))+.1*b);
     amp=max(amp,b);
   }
   X/=P;
   for(int i=1;i<2*B;i++){
     double d=(i-B)*h-X,env=exp(-.05*g*g*d*d);
     if(abs(d)<=5)core+=q[i].s();
     corr=corr+q[i]*C{cos(K*d),sin(K*d)}*env; G+=env*env;
   }
   printf(" %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g",X,sqrt(max(0.,X2/P-X*X)),core/P,P*h,Q*h,E*h,sqrt(corr.s()/(G*P)),amp);
   return P;
 };
 for(int t=0;t<=180*m;t++){
   for(int i=1;i<2*B;i++){
     xn[i]=x[i]*2-xl[i]+acc(x,i)*(dt*dt);
     yn[i]=y[i]*2-yl[i]+acc(y,i)*(dt*dt);
   }
   if(t%m==0){
     printf("%d",t/m);
     double p1=measure(x,xl,xn),p2=measure(y,yl,yn);
     C c{};for(int i=1;i<2*B;i++)c=c+x[i].conj()*y[i];
     printf(" %.15g\n",sqrt(c.s()/(p1*p2)));
   }
   xl.swap(x);x.swap(xn);yl.swap(y);y.swap(yn);
 }
}
