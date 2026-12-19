#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
using C=complex<double>;
int main(){
    cout<<setprecision(16);
    int m,r,prep,sig,L,sub;
    double A,v,testb,tests,testd;
    while(cin>>m>>r>>A>>v>>prep>>sig>>L>>sub>>testb>>tests>>testd){
        const double h=1./m,dt=h/sub,pi=acos(-1.),a=.1,B0=pi*r/6,B=prep==3?0:B0;
        const double b=prep==4?testb:prep==0?.5*(a+hypot(a,B0)):.65,
            sigma=prep==4?tests:prep==1?0:prep==2?.43:B0/2,
            spring=prep==0||prep==3?pow(2*m*m*sin(pi*r/(12.*m*m)),2):.8,
            om=sig*sqrt(1+spring+2*b+a-a*log(A*A)),gamma=1/sqrt(1-v*v),
            beta=b*gamma*gamma,w=gamma*om,q=w*v,drift=(prep==4?testd:prep==2?.8:1.)*v;
        const int c=m*L,n=2*c+1,N=n*n;
        vector<C> prev(N),u(N),next(N),Y(n);
        for(int i=1;i<n-1;i++){
            double x=h*(i-c);
            Y[i]=polar(1.,B*h*x);
            for(int j=1;j<n-1;j++){
                double y=h*(j-c);
                int l=i*n+j;
                u[l]=A*exp(C(-.5*(beta*x*x+b*y*y),-q*x-sigma*x*y));
                prev[l]=u[l]*C(beta*drift*x,w);
            }
        }
        for(int t=0;t<=m*sub;t++){
            double I=0,Q=0,xi=0,yi=0,xq=0,yq=0,xx=0,yy=0;
            for(int i=1;i<n-1;i++){
                double x=h*(i-c);
                for(int j=1;j<n-1;j++){
                    int l=i*n+j;
                    C lap=(u[l- n]+u[l+n]+Y[i]*u[l+1]+conj(Y[i])*u[l-1]-4.*u[l])/(h*h);
                    double intensity=norm(u[l]);
                    C acc=lap-u[l]*(1+spring+a-a*log(max(intensity,1e-150)));
                    if(t==0)prev[l]=u[l]-dt*prev[l]+.5*dt*dt*acc;
                    next[l]=2.*u[l]-prev[l]+dt*dt*acc;
                    double rho=imag(conj(u[l])*(next[l]-prev[l]))/(2*dt),y=h*(j-c);
                    I+=intensity;Q+=rho;xi+=intensity*x;yi+=intensity*y;
                    xq+=rho*x;yq+=rho*y;xx+=intensity*x*x;yy+=intensity*y*y;
                }
            }
            cout<<t*dt<<" "<<xi/I<<" "<<yi/I<<" "<<xq/Q<<" "<<yq/Q<<" "<<I*h*h<<" "<<Q*h*h<<" "<<xx/I<<" "<<yy/I<<"\n";
            prev.swap(u);u.swap(next);
        }
    }
}
