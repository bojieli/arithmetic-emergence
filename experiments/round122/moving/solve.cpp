#include <iostream>
#include <vector>
#include <algorithm>
#include <complex>
#include <cmath>
#include <array>
#include <iomanip>
#include <cassert>
using namespace std;
using Z=complex<double>;
using Cell=array<Z,25>;
using Vec=array<double,3>;
const double pi=acos(-1.),tau=2*pi,K0=.20890894205034952,A=84.79318771573914,B=35.209983648649875;
double freq(double lam,double h){
 double X=2+.04*(-.8+.2*log(A)-lam),Y=2+.04*(-.8+.2*log(B)-lam);
 double f=.5*((X*Y-2)*(X*Y-2)-(X-Y)*(X-Y))-1;
 return acos(min(1.,f))/(4*h);
}
struct Mode{Cell u;double w,err,lam;};
struct System{
 int m,r,n;double h,k,J;
 System(int M,int R):m(M),r(R),n(r%5?25:5),h(.2/m),k(K0/(m*m)),J(1+K0-k){}
 // Retain the exact stride-five phases. For period five its contribution is scalar.
 Mode state(Vec p){
    double x=h*p[0],y=h*p[1],z=h*p[2];
    double a=n==5?1.:k,b=n==5?0.:J;
    Z dx=polar(a,x),Dx=polar(b,5*x);
    double scalar=n==5?4*J*(pow(sin(2.5*x),2)+pow(sin(2.5*y),2)):0;
    double diag[25];
    for(int i=0;i<n;i++){
        double c=y+tau*r*i/25;
        diag[i]=a*(2+2*cos(c))+b*(2+2*cos(5*c));
    }
    Cell u={},v={};for(int i=0;i<n;i++)u[i]=1./sqrt(n);
    double e=0,res=0;
    for(int l=0;l<1500;l++){
        double norm2=0;e=0;
        for(int i=0;i<n;i++){
            v[i]=diag[i]*u[i]+dx*u[(i+1)%n]+conj(dx)*u[(i+n-1)%n]+Dx*u[(i+5)%n]+conj(Dx)*u[(i+n-5)%n];
            norm2+=norm(v[i]);e+=real(conj(u[i])*v[i]);
        }
        res=0;
        for(int i=0;i<n;i++)res+=norm(v[i]-e*u[i]);
        if(res<1.e-25)break;
        double h=1/sqrt(norm2);for(int i=0;i<n;i++)u[i]=v[i]*h;
    }
    assert(res<1e-20);
    // Positive quadratic form avoids subtracting two large numbers near the soft mode.
    double lam=4*k*pow(sin(.5*z),2)+4*J*pow(sin(2.5*z),2)+scalar;
    for(int j:{1,5}){
        if(n==5&&j==5)continue;
        double t=j==1?k:J;Z d=polar(1.,j*x);
        for(int i=0;i<n;i++){
            double c=y+tau*r*i/25;
            lam+=t*(norm(u[i]-d*u[(i+j)%n])+4*norm(u[i])*pow(sin(.5*j*c),2));
        }
    }
    double X=2+.04*(-.8+.2*log(A)-lam),Y=2+.04*(-.8+.2*log(B)-lam);
    double f=.5*((X*Y-2)*(X*Y-2)-(X-Y)*(X-Y))-1;
    return {u,acos(min(1.,f))/(4*h),sqrt(res),lam};
 }
};
double c0(int m){
 double k=K0/(m*m),J=1+K0-k;
 double x=2+.04*(-.8+.2*log(A)),y=2+.04*(-.8+.2*log(B));
 return sqrt(2*.04*(x+y)*(x*y-2)*.04*(k+25*J)/.64);
}
void tensor(int m,int r){
 System S(m,r);
 double w=S.state({0,0,0}).w,c=c0(m);
 cout<<"T "<<m<<" "<<r<<" "<<w<<" "<<c;
 for(double dp:{.04,.02,.01}){
   for(int j=0;j<6;j++){
     Vec p={};p[j%3]=dp;
     if(j>=3)p[(j+1)%3]=dp;
     double a=S.state(p).w;
     if(j<3)cout<<" "<<(a*a-w*w)/(dp*dp*c*c);
     else{
       p[(j+1)%3]*=-1;
       double b=S.state(p).w;
       cout<<" "<<(a*a-b*b)/(4*dp*dp*c*c);
     }
   }
 }
 cout<<"\n";
}
struct Bin{double amp,w;int idx;};
void packet(int m,int r,int axis,int kind,int count,int check){
 System S(m,r);
 double c=c0(m),w0=S.state({0,0,0}).w;
 double p=kind?sqrt(m):w0*.68/(c*sqrt(1-.68*.68));
 Vec dir={};if(axis==3)dir={1/sqrt(3.),1/sqrt(3.),1/sqrt(3.)};else dir[axis]=1;
 double L=200,dp=tau/L,width=18,maxres=0,maxq=0;
 int N=1000*m,n=2*count+1,M=n*n*n;
 assert(2*count+2<N/S.n);
 vector<Bin> a(M);vector<Mode> plane(n*n);
 vector<double> corr[3];for(auto& x:corr)x.resize(M);
 vector<Z> weights[3];for(auto& x:weights)x.resize(M);
 Vec v0={};double wt=0,amps=0,max_amp=0,transfer_error=0;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
   auto q=[&](int l,int d){return (nearbyint(dir[d]*p/dp)+l-count)*dp;};
   double x=q(i,0),y=q(j,1);
   maxq=max(maxq,abs(x)*S.h);
   Mode b=S.state({x,y,0});maxres=max(maxres,b.err);plane[i*n+j]=b;
   // All axial wavenumbers share the same transverse eigenvector.
   for(int l=0;l<n;l++){
      double z=q(l,2);
      double amp=exp(-.5*width*width*(pow(x-dir[0]*p,2)+pow(y-dir[1]*p,2)+pow(z-dir[2]*p,2)));
      int index=(i*n+j)*n+l;
      double lam=b.lam+4*S.k*pow(sin(.5*S.h*z),2)+4*S.J*pow(sin(2.5*S.h*z),2);
      a[index]={amp,freq(lam,S.h),i*n+j};
      wt+=amp*amp;amps+=amp;
      double x0=2+.04*(-.8+.2*log(A)-lam),y0=2+.04*(-.8+.2*log(B)-lam);
      double mm=1,nn=0,pp=0,qq=1;
      for(double x:{x0,y0,y0,x0}){
         double a0=x*mm-pp,b0=x*nn-qq;pp=mm;qq=nn;mm=a0;nn=b0;
      }
      Z factor=polar(1.,-4*S.h*a[index].w);
      Z u=1.,last=(factor-mm)/nn;
      for(int t=0;t<(check?240*m:4);t++){
         double d=(t%4==0||t%4==3)?x0:y0;
         max_amp=max(max_amp,abs(u));
         Z tmp=d*u-last;last=u;u=tmp;
      }
      transfer_error=max(transfer_error,abs(u-(check?polar(1.,-48*a[index].w):factor)));
   }
 }
 int stride[]={n*n,n,1};
 for(int k=0;k<M;k++)for(int d=0;d<3;d++){
    if(k/stride[d]%n==n-1)continue;
    int j=k+stride[d];
    Z z=0;
    for(int l=0;l<S.n;l++)z+=plane[a[k].idx].u[l]*conj(plane[a[j].idx].u[l]);
    weights[d][k]=z*a[k].amp*a[j].amp/wt;
    corr[d][k]=a[j].w-a[k].w;
 }
 Vec start={},last={};double spread=0,peak=0,checkerr=0;
 for(int t=0;t<=48;t+=8){
   for(int d=0;d<3;d++){
      Z z=0;
      for(int k=0;k<M;k++)z+=weights[d][k]*polar(1.,t*corr[d][k]);
      double X=arg(z)/dp;
      if(t==0)start[d]=last[d]=X;
      peak=max(peak,abs(X-last[d]));last[d]=X;
      spread=max(spread,sqrt(-2*log(abs(z)))/dp);
      // Verify a marginal directly by summing intensities at every real-space position.
      if(check && t==48 && d==axis){
        Z direct=0;double H=0;
        for(int j=0;j<N;j++){
            double theta=tau*j/N;
            vector<Z> f(n);for(int i=0;i<n;i++)f[i]=polar(1.,theta*i);
            double mag=0;
            for(int l=0;l<n*n;l++){
                int k=axis==0?l:axis==1?(l/n)*n*n+(l%n):l*n;
                for(int u=0;u<(axis==0?1:S.n);u++){
                    Z b=0;
                    for(int i=0;i<n;i++){
                        Bin& y=a[k+stride[d]*i];
                        b+=y.amp*plane[y.idx].u[axis==0?j%S.n:u]*f[i]*polar(1.,-48*y.w);
                    }
                    mag+=norm(b);
                }
            }
            H+=mag;direct+=polar(mag,theta);
        }
        checkerr=abs(z-direct/H);
      }
   }
 }
 Vec v={};double parallel=0,side=0;
 for(int d=0;d<3;d++){v[d]=(last[d]-start[d])/48/c;parallel+=v[d]*dir[d];}
 for(int d=0;d<3;d++)side+=pow(v[d]-parallel*dir[d],2);
 cout<<"P "<<m<<" "<<r<<" "<<axis<<" "<<kind<<" "<<count<<" "<<p<<" "<<parallel<<" "<<sqrt(side)<<" "<<spread<<" "<<peak<<" "<<maxres<<" "<<maxq<<" "<<check<<" "<<checkerr<<" "<<max_amp<<" "<<transfer_error<<"\n";
}
int main(){
 cout<<setprecision(16);
 int m,r,d,k,n,check;
 while(cin>>m>>r>>d>>k>>n>>check){
    if(d<0)tensor(m,r);
    else packet(m,r,d,k,n,check);
 }
}
