#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
struct C{
 double a,b;
 C operator+(C z)const{return{a+z.a,b+z.b};}
 C operator-(C z)const{return{a-z.a,b-z.b};}
 C operator*(C z)const{return{a*z.a-b*z.b,a*z.b+b*z.a};}
 C operator*(double s)const{return{a*s,b*s};}
 double im(C z)const{return a*z.b-b*z.a;}
 double dot(C z)const{return a*z.a+b*z.b;}
 double norm()const{return dot(*this);}
};
int main(int argc,char**argv){
 int n=atoi(argv[1]),sub=atoi(argv[2]),L=atoi(argv[3]),which=atoi(argv[4]);
 double v=atof(argv[5]),skew=atof(argv[6]);
 int R=n*L,N=2*R+1,p=12*n*n,m=sub*n*n;
 double dt=1./m,h=1./n,ds=h*h,a=.1,G=1/sqrt(1-v*v);
 vector<C> x(N*p),old(N*p),next(N*p),carrier(p);
 for(int j=0;j<p;j++)carrier[j]={cos(2*M_PI*j/p),sin(2*M_PI*j/p)};
 for(int r:{0,1}){
    if(which!=2&&which!=r)continue;
    double u=r==0?v:-v,w=sqrt(1+3*a+pow(2*sin(M_PI*r/p)/ds,2));
    for(int i=1;i<N-1;i++){
      double d=(i-R)*h+(r==0?12:-12),phi=-G*w*u*d+r*skew,A=exp(-.5*a*G*G*d*d);
      C f{A*cos(phi),A*sin(phi)},g=f*C{a*G*G*u*d,w*G};
      for(int j=0;j<p;j++){
        int k=i*p+j;C e=carrier[j*r];
        x[k]=x[k]+f*e;old[k]=old[k]+g*e;
      }
    }
 }
 auto lap=[&](int i,int j){int k=i*p+j;
   return (x[k-p]+x[k+p]-x[k]*2)*(n*n)+(x[k+(j==p-1?1-p:1)]+x[k+(j==0?p-1:-1)]-x[k]*2)*(n*n*n*n);
 };
 auto force=[](double s){return 1.2-.1*log(max(s,1.e-100));};
 for(int i=1;i<N-1;i++)for(int j=0;j<p;j++){
   int k=i*p+j;
   old[k]=x[k]-old[k]*dt+(lap(i,j)-x[k]*force(x[k].norm()))*(.5*dt*dt);
 }
 for(int t=0;t<=m*48;t++){
   for(int i=1;i<N-1;i++)for(int j=0;j<p;j++){
     int k=i*p+j;
     next[k]=x[k]*2-old[k]+(lap(i,j)-x[k]*force(x[k].norm()))*(dt*dt);
   }
   if(t%(m/2)==0){
      double E=0,Q=0,I=0,peak=0;double ir[2]={},qr[2]={},cr[2]={},s[2]={},side[2]={},twt[2]={};
      vector<C> f[2]={vector<C>(N),vector<C>(N)};
      for(int i=1;i<N-1;i++){
        C q[2]={},u[2]={};
        for(int j=0;j<p;j++){
          int k=i*p+j;C y=x[k],z=(next[k]-old[k])*(.5/dt);double S=y.norm();
          q[0]=q[0]+y;q[1]=q[1]+C{carrier[j].dot(y),carrier[j].im(y)};
          u[0]=u[0]+z;u[1]=u[1]+C{carrier[j].dot(z),carrier[j].im(z)};
          E+=.5*(z.norm()-y.dot(lap(i,j))+S*(force(S)+.1));
          Q+=y.im(z);I+=S;peak=max(S,peak);
        }
        for(int r=0;r<2;r++){
          f[r][i]=q[r]*(1./p);
          double wt=q[r].norm()/p,z=(i-R)*h;
          ir[r]+=wt;qr[r]+=q[r].im(u[r])/p;cr[r]+=z*wt;s[r]+=z*z*wt;if((r?-z:z)>0)side[r]+=wt;
        }
      }
      double unit=M_PI/a*h/p;
      printf("%.6g %.14g %.14g %.14g %.14g %.14g %.14g",t*dt,E*unit,Q*unit,I*unit,peak,1-(ir[0]+ir[1])/I,(Q-qr[0]-qr[1])/Q);
      for(int r=0;r<2;r++){
         double c=ir[r]/I<1e-10?0:cr[r]/ir[r];int i=floor(c/h);double z=c/h-i;i+=R;
         if(i<1||i>=N-2)i=R,z=0;
         C A=f[r][i-1],B=f[r][i],D=f[r][i+1],F=f[r][i+2];
         C mid=B+((D-A)*.5+((A+D)*.5-B)*z+(F-D*3+B*3-A)*((z*z-1)/6))*z;
         for(int j=0;j<N;j++)if(abs((j-R)*h-c)<=6)twt[r]+=f[r][j].norm()*p;
         if(ir[r]/I<1e-10)c=0;
         printf(" %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g",ir[r]*unit,qr[r]*unit,c,ir[r]/I<1e-10?0:sqrt(max(0.,s[r]/ir[r]-c*c)),atan2(mid.b,mid.a),sqrt(mid.norm()),ir[r]/I<1e-10?0:side[r]/ir[r],ir[r]/I<1e-10?0:twt[r]/ir[r]);
      }
      printf("\n");
   }
   old.swap(x);x.swap(next);
 }
}
