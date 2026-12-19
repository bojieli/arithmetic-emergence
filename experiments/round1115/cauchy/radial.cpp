// Real five-field spherical rest trajectory. Output u = X - 1 only.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using Vec=std::vector<double>;
constexpr double A=.009208151015845567,W=70;
const double m=sqrt((1-cos(2*M_PI/5))/4);
void rhs(const Vec &x, Vec &dx,int n,double h){
    const int b=5*n;
    std::copy(x.begin()+b,x.end(),dx.begin());
    for(int i=0;i<n-2;i++){
        double a[5];
        for(int k=0;k<5;k++){
            double q=x[5*i+k]; a[k]=q*(2+q);
        }
        for(int k=0;k<5;k++){
            auto X=[&](int j){return x[5*std::abs(j)+k];};
            double q=X(i);
            double p=16*(X(i-1)+X(i+1))-30*q-X(i-2)-X(i+2);
            if(i>0)p+=(2./i)*(8*(X(i+1)-X(i-1))+X(i-2)-X(i+2));
            else p*=3;
            dx[b+5*i+k]=p/(12*h*h)-(1+q)*(2*a[k]-a[(k+4)%5]-a[(k+1)%5])/16;
        }
    }
}
int main(int argc,char**argv){
    if(argc!=5)return 1;
    double h=atof(argv[1]),dt=atof(argv[2]),out_h=atof(argv[3]),out_dt=atof(argv[4]);
    int n=1+lrint(960/h),steps=lrint(182/dt),ih=lrint(out_h/h),it=lrint(out_dt/dt);
    if(fabs(ih*h-out_h)>1.e-10||fabs(it*dt-out_dt)>1.e-10||steps%it||ih<1||it<1)return 2;
    Vec x(10*n),u(x.size()),k(x.size()),sum(x.size());
    for(int i=0;i<n-2;i++)for(int j=0;j<5;j++){
        double B=A*exp(-.5*pow(i*h/W,2)),a=2*M_PI*j/5;
        x[5*i+j]=B*cos(a);x[5*(n+i)+j]=m*B*sin(a);
    }
    for(int s=0;s<=steps;s++){
        if(s%it==0)for(int j=0;j<=lrint(604/h);j+=ih)
            if(fwrite(x.data()+5*j,8,5,stdout)!=5)return 3;
        if(s==steps)break;
        for(int stage=0;stage<4;stage++){
            rhs(stage==0?x:u,k,n,h);
            for(size_t j=0;j<x.size();j++){
                if(stage==0)sum[j]=k[j];else sum[j]+=(stage==3?1.:2.)*k[j];
                if(stage<3)u[j]=x[j]+(stage==2?dt:.5*dt)*k[j];
                else x[j]+=dt/6*sum[j];
            }
        }
    }
}
