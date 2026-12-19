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
 int duration=atoi(argv[12]),release=atoi(argv[13]);
 vector<C> x(2*R+1),last(2*R+1),step(2*R+1);
 double C5=k*pow(2*n*n*sin(M_PI*(r+s)/p),2);
 for(int t=0;t<=m*duration;t++){
   for(int i=1;i<2*R;i++)for(int j=0;j<p;j++){
     int l=i*p+j;
     next[l]=u[l]*2-prev[l]+(spatial(i,j)-u[l]*force(u[l].s()))*(dt*dt);
   }
   if(t==release*m){
      for(int i=1;i<2*R;i++)for(int j=0;j<p;j++){
       C w=basis[(-(j-offset*(i-R))*(r+s)%p+p)%p]*(1./p);
       x[i]=x[i]+u[i*p+j]*w;last[i]=last[i]+prev[i*p+j]*w;
      }
   }
   if(t>=release*m)for(int i=1;i<2*R;i++){
     step[i]=x[i]*2-last[i]+((x[i-1]+x[i+1]-x[i]*2)*(n*n)-x[i]*(C5+force(x[i].s())))*(dt*dt);
   }
   if(t%(m*2)==0){
     double E=0,Q=0,I=0,I5=0,Iother=0,D=0,H=0,T=0,U=0,Q5=0,mean=0,mean2=0;
     vector<int> labels{0,r,s,r+s};
     vector<C> field(2*R+1);
     vector<double> bg(2*R+1),full(2*R+1);
     for(int i=1;i<2*R;i++){
        C c[4]={},acc{},vel{};double S=0;
        for(int j=0;j<p;j++){
          int l=i*p+j;C y=u[l],d=(next[l]-prev[l])*(.5/dt);
          I+=y.s();S+=y.s();Q+=(y.conj()*d).y;
          E+=.5*(d.s()-y.dot(spatial(i,j))+y.s()*(force(y.s())+.1));
          for(int f=0;f<4;f++){
            C w=basis[(-(j-offset*(i-R))*labels[f]%p+p)%p]*(1./p);
            c[f]=c[f]+y*w;
            if(f==3){acc=acc+y*w*force(y.s());vel=vel+d*w;}
          }
        }
        C z=c[3];double b=c[0].s()+c[1].s()+c[2].s(),a=z.s();
        field[i]=z;bg[i]=b;full[i]=S/p;I5+=a;Q5+=(z.conj()*vel).y;mean+=a*(i-R)*h;mean2+=a*pow((i-R)*h,2);
        D+=(acc-z*force(a)).s();H+=vel.s();
        T+=(z-x[i]).s();U+=x[i].s();
     }
     mean/=I5;mean2/=I5;
     double core=0,disjoint=0,major=0,far=0;int best=0;C overlap{};double xc=0,x2=0;
     for(int i=1;i<2*R;i++){
       double w=(i-R)*h,a=field[i].s();
       overlap=overlap+field[i].conj()*x[i];xc+=w*x[i].s();x2+=w*w*x[i].s();
       if(a>field[best].s())best=i;
       if(abs(w-mean)<=5)core+=a;
       if(bg[i]<1e-5)disjoint+=a;
       if(a>bg[i])major+=a;
       if(abs(w)>=8)far+=a;
     }
     printf("%.6g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g",t*dt,E*h/p,Q*h/p,I*h/p,I5*h,I5*p/I,mean,sqrt(max(0.,mean2-mean*mean)),(best-R)*h,core/I5,disjoint/I5,major/I5,far/I5,Q5*h,Q5/I5,sqrt(D/I5),sqrt(T/I5),U/I5,sqrt(H/I5));
     printf(" %.14g %.14g %.14g",U?sqrt(overlap.s()/(U*I5)):0,U?xc/U:0,U?sqrt(max(0.,x2/U-xc*xc/(U*U))):0);
     double pure=0,ratio=0,part=0,sum0=0,sum1=0,sum2=0,totPeak=0;int top=0;
     for(int i=1;i<2*R;i++){
       if(field[i].s()>.5*full[i])pure+=field[i].s();
       if(field[i].s()>.05*field[best].s())ratio=max(ratio,field[i].s()/full[i]);
       if(abs(i-best)<=5*n){
         part+=field[i].s();totPeak+=full[i];
       }
     }
     printf(" %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g",pure/I5,ratio,part/I5,part/totPeak,field[best].s(),full[best],field[best].x,field[best].y);
     C phaseStep{},corr{};double norm=0;
     for(int i=1;i<2*R;i++)phaseStep=phaseStep+field[i+1].conj()*field[i];
     double K=atan2(phaseStep.y,phaseStep.x)/h,om2=C5+1.3-.1*log(max(1.e-100,field[best].s()));
     for(int i=1;i<2*R;i++){
       double d=(i-R)*h-mean,a=exp(-.05*(1+K*K/om2)*d*d);
       corr=corr+field[i]*C{cos(K*d),sin(K*d)}*a;norm+=a*a;
     }
     printf(" %.12g %.12g %.12g\n",K,K/sqrt(om2+K*K),sqrt(corr.s()/(norm*I5)));
   }
   prev.swap(u);u.swap(next);if(t>=release*m){last.swap(x);x.swap(step);}
 }
}
