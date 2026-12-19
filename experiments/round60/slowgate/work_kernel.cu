__global__ void measure_work(double*u,double*v,Model m,const int*dz,double*out,bool energy){
 __shared__ double vec[256];
 int t=threadIdx.x;double val=0;
 for(int i=blockIdx.x*blockDim.x+t;i<m.N;i+=blockDim.x*gridDim.x){
    if(energy){
       double e=0;rhs(u,i,m,dz,e);val+=e+v[i]*v[i];continue;
    }
    int r=i%P,l=i/P,M=m.M,x=l%M,y=l/M%M,w=l/M/M;
    int pos[3]={x,y,w},step=P;
    auto shift=dz+((x%5+5*(y%5)+25*(w%5))*P+r)*6;
    for(int j=0;j<3;j++){
       val+=sq(u[i+step*(pos[j]+1==M?1-M:1)+shift[2*j]]-u[i]);
       step*=M;
    }
 }
 vec[t]=val;for(int s=128;s;s/=2){__syncthreads();if(t<s)vec[t]+=vec[t+s];}
 if(!t)out[blockIdx.x]=vec[0]*m.h*m.h*m.h/P;
}
