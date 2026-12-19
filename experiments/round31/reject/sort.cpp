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
 vector<C> u2(S),prev2(S),next2(S);
 double err=atof(argv[22]);
 C sign=err<0?C{1.,0.}:C{-cos(err),-sin(err)};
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
        if(z)f=f*sign;
        u2[l]=u2[l]+y*f;prev2[l]=prev2[l]+yt*f;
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
 const int N=3;
 int target=r+s;
 C phase[N];
 vector<C> v[N],vl[N],vn[N];
 for(int q=0;q<N;q++){
   phase[q]=basis[q+5].conj();
   v[q].resize(S);vl[q].resize(S);vn[q].resize(S);
 }
 vector<double> coupling(2*R+1);
 for(int i=1;i<2*R;i++){
    double d=((i-R)*h-center)/radius;
    coupling[i]=abs(d)<1?strength*pow(cos(.5*M_PI*d),2):0;
 }
 for(int t=0;t<=duration*m;t++){
   bool sample=t%(m*4)==0;
   double E=0,Q=0,I=0,U=0,V[N]={},F[N]={},X[N]={},X2[N]={},far[N]={},J[N]={};
   vector<double> a5[N];
   if(sample)for(int q=0;q<N;q++)a5[q].resize(2*R+1);
   for(int i=1;i<2*R;i++){
     double W=(i-R)*h,b=coupling[i];
     C fv[N]={},fu{};
     for(int j=0;j<p;j++){
       int l=i*p+j;
       C a=u[l],au=spatial(u,i,j)-a*force(a.s()),xu=au;
       C a2=u2[l],au2=spatial(u2,i,j)-a2*force(a2.s()),xu2=au2;
       C mean=(a+a2)*.5;
       C w{};if(sample){w=basis[(target*j)%p].conj()*(1./p);fu=fu+mean*w;}
       for(int q=0;q<N;q++){
         C z=v[q][l],spring=(mean-z)*b;
         C twist=phase[q]*v[q][l+1-(j==p-1?p:0)]+phase[q].conj()*v[q][l-1+(j==0?p:0)]-z*2;
         C av=spatial(v[q],i,j)-z*1.7+twist*(eps*n*n*n*n);
         C xv=av+spring;
         xu=xu-(a-z)*b;xu2=xu2-(a2-z)*b;
         if(!t)vl[q][l]=xv*(.5*dt*dt);
         vn[q][l]=z*2-vl[q][l]+xv*(dt*dt);
         if(sample){
           fv[q]=fv[q]+z*w;V[q]+=z.s();if(W<center-radius)J[q]+=z.s();
           C zt=(vn[q][l]-vl[q][l])*(.5/dt);
           E+=.5*(zt.s()-z.dot(av)+.5*b*((a-z).s()+(a2-z).s()));Q+=(z.conj()*zt).y;
         }
       }
       if(!t)prev2[l]=a2-prev2[l]*dt+xu2*(.5*dt*dt);
       next2[l]=a2*2-prev2[l]+xu2*(dt*dt);
       if(!t)prev[l]=a-prev[l]*dt+xu*(.5*dt*dt);
       next[l]=a*2-prev[l]+xu*(dt*dt);
       if(sample){
         C at=(next[l]-prev[l])*(.5/dt);
         C at2=(next2[l]-prev2[l])*(.5/dt);
         E+=.25*(at.s()-a.dot(au)+.1*a.s()+at2.s()-a2.dot(au2)+.1*a2.s());
         Q+=.5*((a.conj()*at).y+(a2.conj()*at2).y);
         I+=.5*(a.s()+a2.s());
       }
     }
     if(sample){
       U+=fu.s();
       for(int q=0;q<N;q++){
          double z=fv[q].s();a5[q][i]=z;F[q]+=z;X[q]+=W*z;X2[q]+=W*W*z;
          if(W<center-radius)far[q]+=z;
       }
     }
   }
   if(sample){
     printf("%g %.14g %.14g %.14g %.14g",t*dt,E*h/p,Q*h/p,I*h/p,U*h);
     for(int q=0;q<N;q++){
       double core=0,x=F[q]?X[q]/F[q]:0;
       for(int i=1;i<2*R;i++)if(abs((i-R)*h-x)<=5)core+=a5[q][i];
       printf(" %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g",V[q]*h/p,F[q]*h,V[q]?p*F[q]/V[q]:0,x,F[q]?sqrt(max(0.,X2[q]/F[q]-x*x)):0,F[q]?core/F[q]:0,F[q]?far[q]/F[q]:0,J[q]*h/p);
     }
     printf("\n");
   }
   prev2.swap(u2);u2.swap(next2);prev.swap(u);u.swap(next);
   for(int q=0;q<N;q++){vl[q].swap(v[q]);v[q].swap(vn[q]);}
 }
}
