// One warp handles one visible site's 125 internal values at a time.
__global__ void integrate(double*u,double*p,Model m,double time,double*scratch){
    constexpr int W=8;
    int lane=threadIdx.x%32,warp=threadIdx.x/32;
    double sums[12]={};
    for(int l=blockIdx.x*W+warp;l<m.N/P;l+=gridDim.x*W){
        double a=0,b=0;
        for(int r=lane;r<P;r+=32){a+=u[l*P+r];b+=p[l*P+r];}
        for(int z=16;z;z/=2){
            a+=__shfl_down_sync(0xffffffff,a,z);
            b+=__shfl_down_sync(0xffffffff,b,z);
        }
        if(lane==0){
            int x[3]={l%m.M,l/m.M%m.M,l/m.M/m.M};
            double dist=0;
            for(int j=0;j<3;j++)dist+=sq(remainder(x[j]*m.h-time*m.v*direction(m.axis,j),m.M*m.h));
            a/=P;b/=-P*sqrt(1.3);
            double q=a*a+b*b,r=sqrt(q);
            int k=dist<=36?0:6;
            sums[k]+=a;sums[k+1]+=b;sums[k+2]+=r;
            sums[k+3]+=q*a;sums[k+4]+=q*b;sums[k+5]+=q*r;
        }
    }
    __shared__ double tmp[W][12];
    if(!lane)for(int j=0;j<12;j++)tmp[warp][j]=sums[j];
    __syncthreads();
    if(threadIdx.x<12){
        double t=0;for(int j=0;j<W;j++)t+=tmp[j][threadIdx.x];
        scratch[blockIdx.x*12+threadIdx.x]=t;
    }
}
__global__ void total(double*scratch,double*out){
    int k=threadIdx.x;
    if(k<12){double t=0;for(int j=0;j<2048;j++)t+=scratch[12*j+k];out[k]=t;}
}
