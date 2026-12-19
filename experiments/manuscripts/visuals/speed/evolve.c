// Divergence-form scalar chain. Ghost flux at the far ends is zero.
// Return instantaneous displacement profiles every stride steps.
#include <stdlib.h>
#include <math.h>
#include <string.h>
void evolve(int n,int nf,int stride,double dt,double c,double x0,double sigma,
            const double *b,double *out){
    double *u=calloc(n,sizeof(double)),*v=calloc(n,sizeof(double));
    for(int j=0;j<n;j++){
        double x=j-x0;
        u[j]=exp(-0.5*x*x/(sigma*sigma));
        v[j]=c*x*u[j]/(sigma*sigma);
    }
    for(int k=0;k<stride*(nf-1);k++){
        if(k%stride==0)memcpy(out+n*(k/stride),u,n*sizeof(double));
        double flux=0;
        for(int j=0;j<n;j++){
            double next=(j==n-1)?0:b[j]*(u[j+1]-u[j]);
            v[j]+=(k==0?0.5*dt:dt)*(next-flux);
            flux=next;
        }
        for(int j=0;j<n;j++)u[j]+=dt*v[j];
    }
    memcpy(out+n*(nf-1),u,n*sizeof(double));
    free(v);free(u);
}
