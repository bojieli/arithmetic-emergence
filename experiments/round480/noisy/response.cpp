#include <cmath>
#include <algorithm>
#include <cstring>
constexpr int N=625,D=31,K=702;
extern "C" void run(double *x0, double *theta, int steps, int rate, int tangent, int *S,int *nb,int* terms,double*C,double*out){
    double weights[K]={},v[N][D+1]={},old[N][D+1]={},next[N][D+1];
    int dim=tangent?D+1:1;
    for(int i=0;i<N;i++) v[i][0]=x0[i];
    for(int k=0;k<K;k++)for(int d=0;d<D;d++)weights[k]+=theta[d]*C[k*D+d];
    const bool changed=std::any_of(theta,theta+D,[](double a){return a!=0;});
    for(int step=0;step<steps;step++){
        for(int i=0;i<N;i++){
            auto val=v[i];
            double a[32]={},y[30],grad[30]={};
            double xi=1+val[0],di=0;
            for(int j=0;j<6;j++){
                auto w=v[nb[i*6+j]];
                double xj=1+w[0];
                di-=(xi-xj)*(xi+xj)/16;
                if(tangent)for(int d=1;d<=D;d++) a[d]+=xi*xj/8*w[d];
            }
            a[0]=xi*di;
            if(tangent)for(int d=1;d<=D;d++)a[d]+=(di-.75*xi*xi)*val[d];
            if(changed||tangent){
                for(int l=0;l<29;l++)y[l]=v[S[i*29+l]][0];
                y[29]=1;
                for(int k=0;k<K;k++){
                    auto t=terms+3*k;
                    double p=y[t[0]],q=y[t[1]],r=y[t[2]];
                    double m=p*q*r;
                    a[0]+=weights[k]*m;
                    if(tangent){
                        for(int d=0;d<D;d++)a[d+1]+=m*C[k*D+d];
                        if(changed){
                            grad[t[0]]+=weights[k]*q*r;
                            grad[t[1]]+=weights[k]*p*r;
                            grad[t[2]]+=weights[k]*p*q;
                        }
                    }
                }
                if(tangent&&changed)for(int l=0;l<29;l++)
                    for(int d=1;d<=D;d++)a[d]+=grad[l]*v[S[i*29+l]][d];
            }
            for(int d=0;d<dim;d++)next[i][d]=step==0?val[d]+a[d]/(2*rate*rate):2*val[d]-old[i][d]+a[d]/(rate*rate);
        }
        for(int i=0;i<N;i++)for(int d=0;d<dim;d++){
            old[i][d]=v[i][d];v[i][d]=next[i][d];
            if((step+1)%(rate/2)==0)*out++=v[i][d];
        }
    }
}
