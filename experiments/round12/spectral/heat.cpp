#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;
const double pi=acos(-1.);
double rate(double a,int n){
    double s=asinh(n/a);
    return n*s-a*(cosh(s)-1);
}
void calc(int p,double t,double precision){
    // approximate exp[-t Lxy/2] in Chebyshev polynomials of Axy/4
    int m=1; while(rate(2*t,m)<precision) ++m;
    int D=2*m+1;
    vector<double> c(m+1);
    for(int k=0;k<D;k++){
        double th=2*pi*k/D,w=exp(-4*t*pow(sin(th/2),2))/D;
        for(int n=0;n<=m;n++)c[n]+=w*cos(n*th)*(n==0?1:2);
    }
    // independent W factor uses D-node trapezoid
    double W=0;
    for(int k=0;k<D;k++) W+=exp(-4*t*pow(sin(pi*k/D),2))/D;
    vector<double> heat(p/2+1),err(p/2+1);
    vector<double> a(D+2),b(D+2),diag(D+2),y(D+2);
    int x=m+1,calc=0;
    for(int l=0;l<=p/2;l++){
        double s=2*sin(pi*l/p),g=s/(1+s);
        if(t*g>precision+13){err[l]=exp(-t*g);continue;}
        calc++;
        for(int k=0;k<=m;k++){
            for(int j=1;j<=D;j++)diag[j]=cos(2*pi*((j-x)*(double)l/p+(double)k/D));
            fill(a.begin(),a.end(),0.);
            fill(b.begin(),b.end(),0.);
            fill(y.begin(),y.end(),0.);
            a[x]=1; b[x]=.5*diag[x];b[x-1]=b[x+1]=.25;
            y[x]=c[0]+c[1]*b[x];y[x+1]=y[x-1]=c[1]*.25;
            for(int n=2;n<=m;n++){
                double f=c[n];
                double *__restrict A=a.data(), *__restrict B=b.data(), *__restrict Y=y.data(), *__restrict V=diag.data();
                for(int j=x-n;j<=x+n;j++){
                    A[j]=.5*(B[j-1]+B[j+1])+V[j]*B[j]-A[j];
                    Y[j]+=f*A[j];
                }
                a.swap(b);
            }
            double r=0;for(double v:y)r+=v*v;
            heat[l]+=(k==0?1:2)*r/D;
        }
    }
    for(int q=1;q<=p;q*=2){
        double r=0,e=0;
        for(int j=0;j<q;j++){
            int k=min(j,q-j)*(p/q);
            r+=heat[k]/q;e+=err[k]/q;
        }
        cout<<setprecision(17)<<t<<" "<<q<<" "<<m<<" "<<calc<<" "<<W<<" "<<heat[0]<<" "<<r*W<<" "<<e*W<<" "<<(q>1?heat[p/q]/heat[0]:0.)<<" "<<4*exp(-rate(2*t,m+1))<<"\n";
    }
    cout<<flush;
}
int main(int argc,char**argv){
    for(int t=2;t<=2048;t*=2) calc(1024,t,32);
    for(int t:{2,16,64,128,256,512}) calc(256,t,44);
    for(int p:{32,128,512,1024})for(int i:{1,2}) calc(p,atof(argv[1])*p*i,36);
}
