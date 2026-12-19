// Independent CPU audit of the q-band work. Compile with C++17.
#include <iostream>
#include <iomanip>
#include <vector>
#include <complex>
#include <cmath>
#include <algorithm>
using D=long double;
using C=std::complex<D>;
using V=std::vector<D>;
constexpr D tau=6.283185307179586476925286766559005768394L;
int main(){
 int P,id,n,N; D g;
 std::cin>>P>>id>>n>>N>>g;
 D K=.20890894205034952L/n/n,H=1+.20890894205034952L-K,den=12*(K+H);
 D a=.2L*logl(84.79318771573914L)-.8L,b=-a/(1+.04L*a);
 D f[4]={a,b,b,a};
 D q=4*tau/N,L=6*(K*(1-cosl(q))+H*(1-cosl(5*q)));
 D A=1,B=0,R=0,S=1;
 for(auto l:f){D u=2+.04L*(l-L),c=u*A-R,d=u*B-S;R=A;S=B;A=c;B=d;}
 D t=acosl((A+S)/2),sn=sinl(t),h=.2L/n;
 auto Q=[&](C x,C y){return -B*t/(4*h*h*sn)*(norm(y-(S-A)/(2*B)*x)+sn*sn/(B*B)*norm(x));};
 auto cross=[&](C x,C y,C s,C w){
   D d=(S-A)/(2*B);
   return -B*t/(2*h*h*sn)*real(conj(y-d*x)*(w-d*s)+sn*sn/(B*B)*conj(x)*s);
 };
 std::vector<C> basis(N);
 for(int i=0;i<N;i++)basis[i]=std::polar(1.L/N,-q*i);
 auto fourier=[&](const V& v){C z{};for(int i=0;i<N;i++)z+=v[i]*basis[i];return z;};
 auto edges=[&](auto apply){
    for(int e:{1,5}){
       D w=3*(e==1?K:H);
       for(int i=0;i<N;i++)apply(i,i+e<N?i+e:i+e-N,w);
    }
 };
 auto lap=[&](const V& x){
    V z(N,0);
    edges([&](int i,int j,D w){D d=w*(x[i]-x[j]);z[i]+=d;z[j]-=d;});
    return z;
 };
 for(int r=0;r<3;r++){
   V x(N,0),y(N,0),s(N),u(N),v(N),force(N);
   for(int j=0;j<32;j++){
     int m;D a,b,c,d;std::cin>>m>>a>>b>>c>>d;
     for(int i=0;i<N;i++){
        D p=tau*((long long)i*m%N)/N,cs=cosl(p),sn=sinl(p);
        x[i]+=2*(a*cs-b*sn);y[i]+=2*(c*cs-d*sn);
     }
   }
   D work=0;
   for(int p=0;p<=32;p++){
     C X=fourier(x),Y=fourier(y),U{},V0{};
     if((p&(p-1))==0)std::cout<<std::setprecision(19)<<r<<" "<<p<<" "<<X.real()<<" "<<X.imag()<<" "<<Y.real()<<" "<<Y.imag()<<" "<<Q(X,Y)<<" "<<work<<"\n";
     if(p==32)break;
     for(int j=0;j<4;j++){
       auto lapx=lap(x);
       for(int i=0;i<N;i++){
         s[i]=x[i]-lapx[i]/den;v[i]=1/sqrtl(1+s[i]*s[i]);u[i]=s[i]*v[i];
         D z=s[i]/n;force[i]=-s[i]*(z*z)*(z*z);
       }
       edges([&](int i,int j,D w){
           D d=s[i]-s[j],k=.5L*g*w*d;
           force[i]+=k*(v[i]*v[i]*v[i]*d+2*(u[i]+u[j]));
           force[j]+=k*(v[j]*v[j]*v[j]*d-2*(u[i]+u[j]));
       });
       auto lapf=lap(force);
       C next=(2+.04L*(f[j]-L))*U-V0+.04L*(1-L/den)*fourier(force);
       V0=U;U=next;
       for(int i=0;i<N;i++)y[i]=(2+.04L*f[j])*x[i]-y[i]+.04L*(force[i]-lapx[i]-lapf[i]/den);
       x.swap(y);
     }
     work+=cross(A*X+B*Y,R*X+S*Y,U,V0)+Q(U,V0);
   }
 }
}
