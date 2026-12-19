#pragma once
#include <cmath>
#ifdef __CUDACC__
#define TILTFN __device__ __forceinline__
#else
#define TILTFN inline
#endif
// Table is native little-endian double u[t/.25][r/1][k], shape (729,605,5).
// Outside rest radius 600 set vacuum. Call with 0<=rho, |v|<=.3.
TILTFN void weights8(double x,double *w,double *d){
    for(int i=0;i<8;i++){
        double a=1,b=0;
        for(int j=0;j<8;j++)if(i!=j){
            b=(b*(x-j)+a)/(i-j);
            a*=(x-j)/(i-j);
        }
        w[i]=a;d[i]=b;
    }
}
TILTFN void tilted(const double* tab,double rho,double z,double v,double* u,double* p){
    const double gamma=1/sqrt(1-v*v),Z=gamma*z,T=-v*Z,R=sqrt(rho*rho+Z*Z);
    if(R>600){for(int k=0;k<5;k++)u[k]=p[k]=0;return;}
    int iz=(int)floor(R)-3, it=(int)floor(4*T)-3;
    double wr[8],dr[8],wt[8],dt[8];
    weights8(R-iz,wr,dr);weights8(4*T-it,wt,dt);
    for(int k=0;k<5;k++){
        double x=0,y=0,h=0;
        for(int i=0;i<8;i++){
            int a=i+it,b=k;
            if(a<0){a=-a;b=(5-k)%5;}
            double value=0,slope=0;
            for(int j=0;j<8;j++){
                int r=j+iz;if(r<0)r=-r;
                double f=tab[(605*a+r)*5+b];
                value+=wr[j]*f;slope+=dr[j]*f;
            }
            x+=wt[i]*value;y+=dt[i]*value;h+=wt[i]*slope;
        }
        u[k]=x;
        p[k]=gamma*(4*y-v*(R>0?Z/R:0)*h);
    }
}
#undef TILTFN
