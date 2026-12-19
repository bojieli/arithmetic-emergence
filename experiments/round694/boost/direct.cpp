#include <cmath>
#include <algorithm>
using namespace std;
extern "C" void calc(const double* data, int nt, int nr, int nc, int nq, const double* t0, const double* r0, const double* mu, double v,double dt,double h,double* out){
 double gamma=1/sqrt(1-v*v);
 for(int i=0;i<nq;i++){
    int it=(int)floor(t0[i])-2,ir=(int)floor(r0[i])-2;
    double tw[6],rw[6],td[6],rd[6];
    for(int l=0;l<6;l++){
        double t=1,r=1,a=0,b=0;
        for(int j=0;j<6;j++)if(j!=l){
            double x=(t0[i]-it-j)/(l-j),y=(r0[i]-ir-j)/(l-j);
            a=a*x+t/(l-j);t*=x;
            b=b*y+r/(l-j);r*=y;
        }
        tw[l]=t;rw[l]=r;td[l]=a/dt;rd[l]=b/h;
    }
    double rad=r0[i]*h,flux=0;
    for(int c=0;c<nc;c++){
        double p=0,g=0;
        for(int j=0;j<6;j++){
            double u=0,d=0;
            const double *a=data+((it+j)*nr)*nc+c;
            for(int l=0;l<6;l++){
                int r=ir+l;
                double z=a[abs(r)*nc]*(r>=0?1:-1);
                u+=rw[l]*z;d+=rd[l]*z;
            }
            p+=td[j]*u;g+=tw[j]*(d-u/rad);
        }
        g*=mu[i];
        flux-=(p-v*g)*(g-v*p);
    }
    out[i]=gamma*gamma*flux/nc/(rad*rad);
 }
}
