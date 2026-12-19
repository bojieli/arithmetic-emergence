// C++17. Only initial data, coefficient quantization and the output use floating point.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
#include <iomanip>
#include <cassert>
using I=std::int64_t;
using Vec=std::vector<I>;
double lapse(double x){double c=std::cosh(x/6);return 1-.25/(c*c);}
double bell(double x){double b=1-x*x/4;return b>0?b*b*b*b*b:0;}
double slope(double x){double b=1-x*x/4;return b>0?-2.5*x*b*b*b*b:0;}
int main(){
    int m,b,p,law,reverse;
    while(std::cin>>m>>b>>p>>law>>reverse){
        // law=0 flat, 1 matched, 2 squared
        int n=112*m,T=80*m;
        assert(b+p<62);
        I q=(I(1)<<b)-1,Q=I(1)<<p,A=q/16,H=q/2;
        double dt=.5/m;
        Vec E(n),B(n),alpha(n),beta(n),flux(n);
        for(int i=0;i<n;i++){
            double x=double(i)/m-56,y=x+dt;
            auto speed=[&](double z){return std::pow(lapse(z),law);};
            alpha[i]=std::llround(Q*.5*speed(x));beta[i]=std::llround(Q*.5*speed(y));
            E[i]=std::llround(A*bell(x+16)/speed(x));
            B[i]=std::llround(A*(bell(y+16)/speed(y)+dt*.5*slope(y+16)));
        }
        auto E0=E,B0=B;
        I wraps=0,peak=0;
        auto shear=[&](Vec &out,const Vec& in,const Vec& weight,int offset,int sign){
            for(int i=0;i<n;i++){
                I t=in[i]*weight[i];
                flux[i]=(std::abs(t)+Q/2-1)>>p;
                if(t<0)flux[i]=-flux[i];
            }
            for(int i=0;i<n;i++){
                int j=i+offset;
                if(j<0)j=n-1;
                if(j==n)j=0;
                I x=out[i]+sign*(flux[j]-flux[i]);
                if(x>H){x-=q;wraps++;}
                if(x< -H){x+=q;wraps++;}
                out[i]=x;
                peak=std::max(peak,std::abs(x));
            }
        };
        double mass[2]={},moment[2]={};
        for(int t=0;t<=T;t++){
            for(int j=0;j<2;j++){
                double signal=double(E[(44+24*j)*m])/A;
                mass[j]+=signal*signal;moment[j]+=t*dt*signal*signal;
            }
            if(t==T)break;
            shear(B,E,alpha,1,-1);
            shear(E,B,beta,-1,1);
            if(b==5 && t==0)assert(E==E0 && B==B0);
        }
        I forward=wraps;
        bool frozen=E==E0 && B==B0;
        if(reverse){
            for(int t=0;t<T;t++){
                shear(E,B,beta,-1,-1);
                shear(B,E,alpha,1,1);
            }
            assert(E==E0 && B==B0 && wraps==2*forward);
        }
        std::cout<<std::setprecision(17)<<forward<<" "<<peak<<" "<<frozen;
        for(int j=0;j<2;j++)std::cout<<" "<<mass[j]*dt<<" "<<(mass[j]?moment[j]/mass[j]:-1);
        std::cout<<"\n";
    }
}
