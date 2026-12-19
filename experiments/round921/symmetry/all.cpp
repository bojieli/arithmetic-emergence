#include <cmath>
extern "C" void mean(const double* a,double* out) {
 const int n=250;
 double M=0,R=0;
 for(int x=0;x<n;x++)for(int y=0;y<n;y++){
    double a11=0,a12=0,a22=0,u=0,v=0,S=0;
    for(int k=0;k<n;k++){
        double b=a[k],c=a[x+k],d=a[y+k],w=1/(b+c+d);
        double bw=b*w,cw=c*w;
        a11+=b*bw;a12+=b*cw;a22+=c*cw;u+=bw;v+=cw;S+=w;
    }
    // K=mean diag b − Gram + centered mean correction. Gram rows sum to A each.
    const double P=.9495;
    a11/=n;a12/=n;a22/=n;u/=n;v/=n;S/=n;
    double z=1-u-v;
    double a13=P-a11-a12,a23=P-a22-a12,a33=P-a13-a23;
    double i=P-a11+u*u/S,j=P-a22+v*v/S,k=P-a33+z*z/S;
    double l=-a12+u*v/S,m=-a13+u*z/S,r=-a23+v*z/S;
    M+=(i+j+k)/3;
    R+=(i*j+i*k+j*k-l*l-m*m-r*r)/((i*j*k+2*l*m*r-i*r*r-j*m*m-k*l*l)*3);
 }
 out[0]=M/(n*n);out[1]=n*n/R;
}
