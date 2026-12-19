#include <cmath>
#include <array>
#include <complex>
#include <vector>
#include <iostream>
using namespace std;
using C=complex<double>;
const int L=20,N=L*L*L*5;
int ix(int x,int y,int z,int w){return ((((x+30)%L)*L+(y+30)%L)*L+(w+30)%L)*5+(z+50)%5;}
int main(){
 cout.precision(16);
 double V[5]={1,1,1,1,1};
 for(int t=0;t<150;t++){
   double g[5];for(int i=0;i<5;i++)g[i]=V[(i+1)%5]+V[(i+4)%5]+(4+2*cos(2*M_PI*i/5))*V[i];
   for(int i=0;i<5;i++)V[i]=g[i]/g[0];
 }
 vector<array<int,6>> G(N);
 vector<int> detectors;
 for(int x=-10;x<10;x++)for(int y=-10;y<10;y++)for(int z=0;z<5;z++)for(int w=-10;w<10;w++){
    int i=ix(x,y,z,w);G[i]={ix(x-1,y,z,w),ix(x+1,y,z,w),ix(x,y-1,z-x,w),ix(x,y+1,z+x,w),ix(x,y,z,w-1),ix(x,y,z,w+1)};
    if(w==4)detectors.push_back(i);
 }
 double carr[]={.6,1.,1.4,.9,1.3};
 for(int j=0;j<5;j++)for(double eps:{1.e-5,1.e-7,1.e-8}){
    int q=j>2;double k=carr[j],K=q?1.0335520108566278:0.,phase=2*asin(.1*sqrt(.8-.1*log(.25)+K+4*pow(sin(k/2),2)));
    vector<C> field(N),hv(N);vector<double> base(N);
    for(int x=-10;x<10;x++)for(int y=-10;y<10;y++)for(int z=0;z<5;z++)for(int w=-10;w<10;w++){
       int i=ix(x,y,z,w);double g=(x-2)*(x-2)+y*y+w*w;
       base[i]=.5+(g>36?0.:.06*exp(-g/8.));
       hv[i]=polar(exp(-(x*x+y*y)/32.)*(q?V[(x+10)%5]:1.),2*M_PI*q*z/5);
       field[i]=hv[i]*polar(exp(-(w+4)*(w+4)/12.5),k*(w+4));
    }
    C series[100]={};
    for(int imag=0;imag<2;imag++)for(int sign:{-1,1}){
        vector<double> u(N),p(N);
        C h=imag?C(0,-1):C(1,0);
        for(int i=0;i<N;i++){u[i]=base[i]+eps*sign*real(h*field[i]);p[i]=.5+eps*sign*real(h*field[i]*polar(1.,phase));}
        for(int t=0;t<100;t++){
            for(int i=0;i<N;i++){
               double a=u[i],s=0;for(int l:G[i])s+=u[l]-a;
               p[i]=2*a-p[i]+.04*(s-a+(a?.1*a*log(a*a):0.));
            }
            p.swap(u);
            C v=0.;for(int i:detectors)v+=(u[i]-.5)*conj(hv[i]);
            series[t]+=conj(h)*(sign/(10*eps))*v;
        }
    }
    for(int t=0;t<100;t++)cout<<j<<" "<<eps<<" "<<t<<" "<<series[t].real()<<" "<<series[t].imag()<<"\n";
 }
}
