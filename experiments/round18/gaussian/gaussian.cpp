#include <vector>
#include <cstdio>
#include <cmath>
#include <algorithm>
#include <cassert>
using namespace std;
struct Z{
 double a,b;
 Z operator+(Z o)const{return {a+o.a,b+o.b};}
 Z operator-(Z o)const{return {a-o.a,b-o.b};}
 Z operator*(double x)const{return {x*a,x*b};}
 double dot(Z o)const{return a*o.a+b*o.b;}
 double im(Z o)const{return a*o.b-b*o.a;}
 double sq()const{return dot(*this);}
};
#include <cstdlib>
int main(int argc,char**argv){
 int m=atoi(argv[1]),r=atoi(argv[2]),sub=atoi(argv[3]),pad=atoi(argv[4]);
 double v=atof(argv[5]);int axis=atoi(argv[6]);
 const int X=(16+pad)*m,R=(12+pad)*m,Y=2*R+1,D=Y*Y,N=(2*X+1)*D,p=12*m*m;
 const double cut=1e-100,h=1./m,dt=h/sub,alpha=.1,lambda=pow(2*m*m*sin(M_PI*r/p),2),mu=1+lambda,w=sqrt(mu+3*alpha),g=1./sqrt(1.-v*v);
 const int steps=16*m*sub;
 vector<Z> q(N),old(N),next(N);
 double dx=axis==0?1.:sqrt(.5),dy=axis==0?0.:sqrt(.5);
 auto lap=[&](int i){return (q[i-1]+q[i+1]+q[i-Y]+q[i+Y]+q[i-D]+q[i+D]-q[i]*6)*(m*m);};
 auto coeff=[&](double s){return mu-alpha*log(max(s,cut));};
 auto potential=[&](double s){return s*(coeff(s)+alpha*(s>cut))-alpha*(s>cut?cut:0.);};
 for(int j=-X+1;j<X;j++)for(int k=-R+1;k<R;k++)for(int l=-R+1;l<R;l++){
   int i=(j+X)*D+(k+R)*Y+l+R;
   double d=(j*dx+k*dy)*h,L=(j*dy-k*dx)*h;
   double a=exp(-.5*alpha*(pow(g*(d+8*v),2)+L*L+l*l*h*h)),phi=-w*g*v*(d+8*v);
   q[i]={a*cos(phi),a*sin(phi)};
 }
 for(int j=-X+1;j<X;j++)for(int k=-R+1;k<R;k++)for(int l=-R+1;l<R;l++){
   int i=(j+X)*D+(k+R)*Y+l+R;
   Z u=q[i],vel=u*(alpha*g*g*v*((j*dx+k*dy)*h+8*v))+Z{-u.b,u.a}*(g*w);
   old[i]=u-vel*dt+(lap(i)-u*coeff(u.sq()))*(.5*dt*dt);
 }
 for(int n=0;n<=steps;n++){
   for(int j=1;j<2*X;j++)for(int k=1;k<2*R;k++)for(int i=j*D+k*Y+1;i<j*D+k*Y+2*R;i++)
       {double s=q[i].sq();next[i]=q[i]*2-old[i]+(lap(i)-q[i]*coeff(s))*(dt*dt);}
   if(n%(m*sub)==0){
     double wt=0,c=0,d=0,f=0,sx=0,E=0,Q=0,inside=0,peak=0;
     for(int j=-X+1;j<X;j++)for(int k=-R+1;k<R;k++)for(int l=-R+1;l<R;l++){
         int i=(j+X)*D+(k+R)*Y+l+R;
         Z u=q[i],ut=(next[i]-old[i])*(.5/dt);
         double s=u.sq();
         wt+=s;c+=j*s;d+=k*s;f+=l*s;sx+=(j*j+k*k+l*l)*s;
         E+=.5*(ut.sq()-u.dot(lap(i))+potential(s));
         Q+=u.im(next[i])/dt;
         peak=max(peak,s);
     }
     c/=wt;d/=wt;f/=wt;
     auto cubic=[](Z a,Z b,Z c,Z d,double t){return b+((c-a)*.5+((a+c)*.5-b)*t+(d-c*3+b*3-a)*((t*t-1)/6))*t;};
     int ix=floor(c),iy=floor(d),iz=floor(f);
     Z a[4],b[4];
     for(int j=-1;j<=2;j++){
       for(int k=-1;k<=2;k++){
         int i=(ix+X+j)*D+(iy+R+k)*Y+iz+R;
         a[k+1]=cubic(q[i-1],q[i],q[i+1],q[i+2],f-iz);
       }
       b[j+1]=cubic(a[0],a[1],a[2],a[3],d-iy);
     }
     Z u=cubic(b[0],b[1],b[2],b[3],c-ix);
     for(int j=-X+1;j<X;j++)for(int k=-R+1;k<R;k++)for(int l=-R+1;l<R;l++)
       if((j-c)*(j-c)+(k-d)*(k-d)+(l-f)*(l-f)<=40*m*m)inside+=q[(j+X)*D+(k+R)*Y+l+R].sq();
     printf("%.8g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g\n",n*dt,c*h,d*h,f*h,atan2(u.b,u.a),sqrt(u.sq()),sqrt(sx/wt-c*c-d*d-f*f)*h,E*h*h*h,Q*h*h*h,inside/wt,wt*h*h*h,peak);
   }
   old.swap(q);q.swap(next);
 }
}
