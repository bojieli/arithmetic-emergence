#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
using namespace std;
constexpr int p=PRIME,B=p*p;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),end=atof(argv[3]),m;
 int N=lround(240/h),cut=lround(80/h),L=(N+2)*B;
 vector<double> u(L),v(L),a(L),V(N+1),D(N+1,1.);
 if(fread(&m,8,1,stdin)!=1||fread(u.data(),8,L,stdin)!=L||fread(v.data(),8,L,stdin)!=L)return 1;
 int left[B],right[B];
 double A[p][p]={};
 for(int i=0;i<B;i++){int x=i/p,z=i%p;left[i]=x*p+(z+p-x)%p;right[i]=x*p+(z+x)%p;}
 for(int i=0;i<p;i++)for(int j=0;j<p;j++)for(int k=1;k<=p/2;k++)A[i][j]+=k*sin(2*M_PI*k*(i-j)/p)/p;
 for(int i=0;i<L;i++){u[i]*=h*(i/B);v[i]*=h*(i/B);}
 for(int i=1;i<N;i++)if(i*h>160)D[i]=exp(-.5*dt*pow((i*h-160)/80,3));
 auto acc=[&](){
 for(int i=1;i<N;i++){
  int o=i*B;double r=i*h,b[B],e=0;
  for(int j=0;j<B;j++){double x=u[o+j]/r;b[j]=x*(2+x);}
  for(int j=0;j<B;j++){
   int k=o+j;
   double g=(4*b[j]-b[(j+p)%B]-b[(j+B-p)%B]-b[left[j]]-b[right[j]])/(8*m*m);
   e+=g*b[j];
   double l=i>1?u[k-2*B]:-u[k];
   a[k]=(-l+16*(u[k-B]+u[k+B])-30*u[k]-u[k+2*B])/(12*h*h)-(r+u[k])*g*.5;
  }
  V[i]=e/8;
 }};
 auto J=[&](int i,double *w){
    double s=0;
    for(int j=0;j<B;j+=p)for(int z=0;z<p;z++){
       double y=0;
       for(int k=0;k<p;k++)y+=A[z][k]*u[i*B+j+k];
       s+=w[j+z]*y;
    }
    return s;
 };
 auto derivative=[&](int k,int i){return ((i>1?u[k-2*B]:-u[k])-u[k+2*B]+8*(u[k+B]-u[k-B]))/(12*h)-u[k]/(i*h);};
 double C=4*M_PI/B,flux=0,old=0,QF=0,oldQ=0,work=0;
 acc();
 puts("t E20 E40 E80 Etot F intF work Q80 intQF");
 double c[p][p],s[p][p];
 for(int n=0;n<=p/2;n++)for(int z=0;z<p;z++){
   c[n][z]=cos(2*M_PI*n*z/p);
   s[n][z]=sin(2*M_PI*n*z/p);
 }
 for(int t=0;t<=lround(end/dt);t++){
    double F=0;
    for(int k=cut*B;k<(cut+1)*B;k++)F-=C*v[k]*derivative(k,cut);
    double q=-C/(12*h)*(16*J(cut,&u[(cut+1)*B])-J(cut-1,&u[(cut+1)*B])-J(cut,&u[(cut+2)*B]));
    if(t){flux+=dt*.5*(F+old);QF+=dt*.5*(q+oldQ);}
    old=F;oldQ=q;
    if(t%lround(.1/dt)==0){
    printf("%.5f %.15g",t*dt,F);
    for(int n=0;n<=p/2;n++){
       double current=0;
       for(int x=0;x<p;x++){
         double vc=0,vs=0,xc=0,xs=0;
         for(int z=0;z<p;z++){
            int k=cut*B+x*p+z;
            double d=derivative(k,cut);
            vc+=v[k]*c[n][z];vs+=v[k]*s[n][z];xc+=d*c[n][z];xs+=d*s[n][z];
         }
         current-=C*(vc*xc+vs*xs)*(n?2:1)/p;
       }
       printf(" %.15g",current);
    }
    printf(" %.15g\n",q);
    }
    if(false){
       double e=0,Q=0;printf("%.5f",t*dt);
       for(int i=1;i<N;i++){
          double y=V[i]*i*i*h*h;
          for(int k=i*B;k<(i+1)*B;k++){double r=derivative(k,i);y+=.5*(r*r+v[k]*v[k]);}
          y*=C*h;
          if(i==cut||i==cut/2||i==cut/4)printf(" %.15g",e+y/3);
          e+=y*(i%2?4:2)/3;
          if(i<=cut)Q+=J(i,&v[i*B]);
       }
       printf(" %.15g %.15g %.15g %.15g %.15g %.15g\n",e,F,flux,work,C*h*Q,QF);fflush(stdout);
    }
    for(int i=1;i<N;i++){
       double d=D[i],s=0;
       for(int k=i*B;k<(i+1)*B;k++){s+=v[k]*v[k];v[k]=v[k]*d+.5*dt*a[k];u[k]+=dt*v[k];}
       work+=C*h*.5*s*(1-d*d);
    }
    acc();
    for(int i=1;i<N;i++){
       double d=D[i],s=0;
       for(int k=i*B;k<(i+1)*B;k++){v[k]+=.5*dt*a[k];s+=v[k]*v[k];v[k]*=d;}
       work+=C*h*.5*s*(1-d*d);
    }
 }
}
