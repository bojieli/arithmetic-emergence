// Inverse Fourier-Laplace propagation on R^3 in symmetric gauge.
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
using C=complex<double>;
const double pi=acos(-1);
const C I(0,1);
// Fourier transform of exp(-i*c*t) sin^4(pi*t/D), supported on [0,D].
C spectrum(C z,double c,double D){
    C s=z-c;
    double v=2*pi/D;
    return (exp(I*s*D)-1.)/I*(1.5*pow(v,4)/(s*(s*s-v*v)*(s*s-4*v*v)));
}
C transfer(C z,double L,double ct,double B,double tail){
    // Scale by 4*pi*L to make the direct ray have unit amplitude.
    if(!B)return exp(I*z*L);
    double w=L*ct,u=B*L*L*(1-ct*ct)/2.;
    double prev=0,a=exp(-u/2);
    C sum=0;
    for(int j=0;;++j){
        C k=sqrt(z*z-B*(2*j+1));
        if(k.imag()<0)k=-k;
        if(k.imag()*w>tail)break;
        sum+=a*exp(I*k*w)/k;
        double next=((2*j+1-u)*a-j*prev)/(j+1);
        prev=a;a=next;
    }
    return I*B*L*sum;
}
int main(int argc,char**argv){
    double period=atof(argv[1]),high=atof(argv[2]),eta=atof(argv[3]),tail=atof(argv[4]);
    int nt=atoi(argv[5]);
    int nf=floor(high*period/(2*pi));
    cout<<setprecision(15);
    for(int r:{0,1,4})for(double L:{3.,5.,7.})for(double ct:{1.,.6}){
        if(!r&&ct!=1.)continue;
        double bandwidth=atof(argv[6]);
        const int n=14*nt+1;
        vector<array<C,4>> y(n);
        for(int l=-nf;l<=nf;l++){
            C z(2*pi*l/period,eta);
            C g=transfer(z,L,ct,pi*r/6,tail)/period;
            if(bandwidth>0)g*=pow(bandwidth/(bandwidth-I*z),2);
            C e=exp(-I*z/(double)nt);
            C a=g*spectrum(z,3.,1.5),b=g*spectrum(z,3.,3.),c=g*spectrum(z,9.,1.5),d=g*spectrum(z,9.,3.);
            for(int j=0;j<n;j++){
                y[j][0]+=a; y[j][1]+=b; y[j][2]+=c; y[j][3]+=d;
                a*=e;b*=e;c*=e;d*=e;
            }
        }
        for(int j=0;j<4;j++){
            cout<<r<<' '<<L<<' '<<ct<<' '<<(j<2?3:9)<<' '<<(j%2?3.:1.5)<<' '<<transfer(I,L,ct,pi*r/6,tail).real();
            for(auto a:y)cout<<' '<<abs(a[j]);
            cout<<'\n';
        }
    }
}
