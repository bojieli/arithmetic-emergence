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
 for(int z:{0,r,s}){
   double v=(z==0?0:z==r?.5:-.5),a=z==0?seed:A;
   if(!a||(z==r&&!(mask&1))||(z==s&&!(mask&2)))continue;
   double w=sqrt(1+3*alpha-2*alpha*log(a)+k*pow(2*sin(M_PI*z/p)/ds,2)),g=1/sqrt(1-v*v);
   for(int i=1;i<2*R;i++){
     double d=(i-R)*h+v*separation,amp=a*exp(-.5*alpha*g*g*d*d);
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
 for(int t=0;t<=m*32;t++){
   for(int i=1;i<2*R;i++)for(int j=0;j<p;j++){
     int l=i*p+j;
     next[l]=u[l]*2-prev[l]+(spatial(i,j)-u[l]*force(u[l].s()))*(dt*dt);
   }
   if(t%(m/2)==0){
     double E=0,Q=0,I=0;vector<double> M(6);
     vector<int> labels{0,r,s,r+s,r-s,s-r};
     C center{};
     for(int i=1;i<2*R;i++){
        C c[6]={};
        for(int j=0;j<p;j++){
          int l=i*p+j;C y=u[l],d=(next[l]-prev[l])*(.5/dt);
          I+=y.s();Q+=(y.conj()*d).y;
          E+=.5*(d.s()-y.dot(spatial(i,j))+y.s()*(force(y.s())+.1));
          for(int f=0;f<6;f++)c[f]=c[f]+y*basis[((-j*labels[f])%p+p)%p];
        }
        for(int f=0;f<6;f++)M[f]+=c[f].s()/p;
        if(i==R)center=c[3]*(1./p);
     }
     double wt=M_PI/alpha*h/p;
     printf("%.6g %.15g %.15g %.15g %.15g %.15g",t*dt,E*wt,Q*wt,I*wt,center.x,center.y);
     for(double z:M)printf(" %.15g",z/I);
     printf("\n");
   }
   prev.swap(u);u.swap(next);
 }
}
