__global__ void exchange(double*u,double*v,double*U,double*V,Model m,int axis,int power,int stage,int*stats){
    int idx=blockIdx.x*blockDim.x+threadIdx.x;
    if(idx>=m.N)return;
    int M=m.M,l=idx/P,r=idx%P,x[3]={l%M,l/M%M,l/M/M};
    if(radius2(x,m)>m.r2)return;
    int cell=5*(x[(axis+1)%3]%5)+x[(axis+2)%3]%5;
    int digit=routeDigit[((power+2)*10+stage)*25+cell];
    int j=digit?(axis+(digit-1)/2)%3:axis;
    int n=digit?(digit%2?-1:1):0;
    int z[3]={r%5,r/5%5,r/25},a=(j+1)%3,b=(j+2)%3;
    z[a]=(z[a]+3*n*x[b]+10*M)%5;z[b]=(z[b]-3*n*x[a]+10*M)%5;
    x[j]=(x[j]+M+n)%M;
    if(radius2(x,m)>m.r2){
        if(!r)atomicAdd(stats,1);
        return;
    }
    int k=((x[2]*M+x[1])*M+x[0])*P+25*z[2]+5*z[1]+z[0];
    if(!r&&idx!=k)atomicAdd(stats+3,1);
    double s=u[idx],t=v[idx];
    u[idx]=U[k];v[idx]=V[k];U[k]=s;V[k]=t;
}
__global__ void onsite(double*u,double*v,double*U,double*V,Model m){
    int idx=blockIdx.x*blockDim.x+threadIdx.x;
    if(idx>=m.N)return;
    int M=m.M,l=idx/P,x[3]={l%M,l/M%M,l/M/M};
    if(radius2(x,m)>m.r2)return;
    double s=u[idx],t=v[idx];u[idx]=U[idx];v[idx]=V[idx];U[idx]=s;V[idx]=t;
}
