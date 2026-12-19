__global__ void makemap(int*map,Model m,int axis,int power,int stage,bool local,int*stats){
    int l=blockIdx.x*blockDim.x+threadIdx.x;if(l>=m.N/P)return;
    int M=m.M,x[3]={l%M,l/M%M,l/M/M},start[3]={x[0],x[1],x[2]},z[3]={0,0,0};
    int steps=0;
    if(!local||radius2(x,m)<=m.r2){
       do{
          int cell=5*(x[(axis+1)%3]%5)+x[(axis+2)%3]%5;
          int digit=routeDigit[((power+2)*10+stage)*25+cell];
          int j=digit?(axis+(digit-1)/2)%3:axis;
          int amount=digit?(digit%2?-1:1):0;
          int i=(j+1)%3,k=(j+2)%3;
          z[i]=(z[i]+3*amount*x[k]+10*M)%5;z[k]=(z[k]-3*amount*x[i]+10*M)%5;
          x[j]=(x[j]+M+amount)%M;
          if(++steps>25*M){atomicExch(stats+4,1);break;}
       }while(local&&radius2(x,m)>m.r2);
    }
    if(steps>1){
       int dist=0;
       for(int j=0;j<3;j++)dist+=abs(delta(x[j]-start[j],M));
       atomicAdd(stats,1);atomicMax(stats+1,steps);atomicMax(stats+2,dist);
    }
    int out=((x[2]*M+x[1])*M+x[0])*P+25*z[2]+5*z[1]+z[0];
    if(out!=l*P)atomicAdd(stats+3,1);
    map[l]=out;
}
__global__ void apply(double*u,double*v,double*w,double*q,int*map,int N){
    int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
    int r=i%P,b=map[i/P],s=b%P;
    int k=b-s+(r%5+s%5)%5+5*((r/5%5+s/5%5)%5)+25*((r/25+s/25)%5);
    w[k]=u[i];q[k]=v[i];
}
__global__ void meter(double*u,double*v,Model m,const int*dz,double*out){
    __shared__ double vec[256];
    int t=threadIdx.x;double val=0;
    for(int i=blockIdx.x*blockDim.x+t;i<m.N;i+=blockDim.x*gridDim.x){
        double e=0;rhs(u,i,m,dz,e);val+=e+v[i]*v[i];
    }
    vec[t]=val;
    for(int s=128;s;s/=2){__syncthreads();if(t<s)vec[t]+=vec[t+s];}
    if(!t)out[blockIdx.x]=vec[0]*m.h*m.h*m.h/P;
}
