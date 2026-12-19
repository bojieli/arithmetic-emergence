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
 auto spatial=[&](const vector<C>&u,int i,int j){int l=p*i+j;
   return (u[l+p+offset-(j+offset>=p?p:0)]+u[l-p-offset+(j<offset?p:0)]-u[l]*2)*(n*n)
         +(u[l+1-(j==p-1?p:0)]+u[l-1+(j==0?p:0)]-u[l]*2)*(k*n*n*n*n);
 };
 auto force=[](double x){return 1.2-.1*log(max(x,1.e-100));};
 int duration=atoi(argv[12]);
 double strength=atof(argv[18]),eps=atof(argv[19]),center=atof(argv[20]),radius=atof(argv[21]);
 vector<C> v(S),vl(S),vn(S),wave(p),f(2*R+1);
 for(int j=0;j<p;j++)wave[j]=basis[(5*j)%p];
 for(int t=0;t<=duration*m;t++){
   bool sample=t%(2*m)==0;
   double E=0,Q=0,I=0,U=0,V=0,F=0,X=0,X2=0,far=0,J=0,Amax=0;
   C ph{};
   for(int i=1;i<2*R;i++){
     double W=(i-R)*h,d=(W-center)/radius,b=abs(d)<1?strength*pow(cos(.5*M_PI*d),2):0;
     C diff{},fv{},fu{};
     if(b||sample)for(int j=0;j<p;j++){
       int l=i*p+j;
       C w=wave[j].conj()*(1./p);
       fu=fu+u[l]*w;fv=fv+v[l]*w;
     }
     diff=(fu-fv)*(b*(1-eps));
     if(sample){
       f[i]=fv*basis[((offset*(i-R)*5)%p+p)%p];
       ph=ph+f[i].conj()*f[i-1];
       Amax=max(Amax,fv.s());U+=fu.s();F+=fv.s();X+=W*fv.s();X2+=W*W*fv.s();
       if(W<center-radius)far+=fv.s();
       E+=.5*p*b*(1-eps)*(fu-fv).s();
     }
     for(int j=0;j<p;j++){
       int l=i*p+j;
       C a=u[l],z=v[l],forceC=wave[j]*diff+(a-z)*(b*eps);
       C au=spatial(u,i,j)-a*force(a.s()),av=spatial(v,i,j)-z*force(z.s());
       C xu=au-forceC,xv=av+forceC;
       if(!t){
         prev[l]=a-prev[l]*dt+xu*(.5*dt*dt);
         vl[l]=z+xv*(.5*dt*dt);
       }
       next[l]=a*2-prev[l]+xu*(dt*dt);vn[l]=z*2-vl[l]+xv*(dt*dt);
       if(sample){
         C at=(next[l]-prev[l])*(.5/dt),zt=(vn[l]-vl[l])*(.5/dt);
         E+=.5*(at.s()+zt.s()-a.dot(au)-z.dot(av)+.1*(a.s()+z.s())+b*eps*(a-z).s());
         Q+=(a.conj()*at).y+(z.conj()*zt).y;
         I+=a.s();V+=z.s();if(W<center-radius)J+=z.s();
       }
     }
   }
   if(sample){
     X=F?X/F:0;X2=F?sqrt(max(0.,X2/F-X*X)):0;
     double core=0,K=atan2(ph.y,ph.x)/h,g2=1+K*K/(1.3+k*pow(2*n*n*sin(M_PI*5/p),2)-.1*log(max(1.e-100,Amax))),G=0;
     C corr{};
     for(int i=1;i<2*R;i++){
       double d=(i-R)*h-X;
       if(abs(d)<=5)core+=f[i].s();
       double g=exp(-.05*g2*d*d);G+=g*g;
       corr=corr+f[i]*C{cos(K*d),sin(K*d)}*g;
     }
     printf("%g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g\n",t*dt,E*h/p,Q*h/p,I*h/p,V*h/p,U*h,F*h,V?p*F/V:0,X,X2,F?core/F:0,F?far/F:0,J?p*far/J:0,K,F?sqrt(corr.s()/(F*G)):0);
   }
   prev.swap(u);u.swap(next);vl.swap(v);v.swap(vn);
 }
}
