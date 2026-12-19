__global__ void meter(double*u,double*v,Model m,const int*dz,double*out){
    __shared__ double vec[256],ex[256];
    int t=threadIdx.x,M=m.M;double val=0,ext=0;
    for(int i=blockIdx.x*blockDim.x+t;i<m.N;i+=blockDim.x*gridDim.x){
        double e=0;rhs(u,i,m,dz,e);e+=v[i]*v[i];val+=e;
        int l=i/P;
        if(abs(delta(l%M-m.ctr[0],M))>m.core||abs(delta(l/M%M-m.ctr[1],M))>m.core||abs(delta(l/M/M-m.ctr[2],M))>m.core)ext+=e;
    }
    vec[t]=val;ex[t]=ext;
    for(int s=128;s;s/=2){__syncthreads();if(t<s){vec[t]+=vec[t+s];ex[t]+=ex[t+s];}}
    if(!t){double w=m.h*m.h*m.h/P;out[blockIdx.x]=vec[0]*w;out[2048+blockIdx.x]=ex[0]*w;}
}
