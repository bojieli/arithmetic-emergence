from pathlib import Path
src=Path('metric.cu').read_text().split('int main(')[0]
src=src[:src.index('__global__ void observe')]+r'''
__global__ void momentum(Spec a,double2 *v,double2 *z,double* u,double4 *store){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 int L=a.L,w=i/(L*L),x=i%L,d=L*L;
 int xr=x==L-1?i+1-L:i+1,xl=x?i-1:i+L-1;
 int wr=w==L-1?i+d-a.M:i+d,wl=w?i-d:i+a.M-d;
 auto p=v[i],t=z[i];double s=.8-.1*log(u[i]*u[i]);
 double4 val=make_double4((t.x*(v[xr].x-v[xl].x)+t.y*(v[xr].y-v[xl].y))/(2*a.dt),
      (t.x*(v[wr].x-v[wl].x)+t.y*(v[wr].y-v[wl].y))/(2*a.dt),
      .5*a.dt*(s-.8+.1*log(u[xr]*u[xr]))*(p.x*v[xr].x+p.y*v[xr].y),
      .5*a.dt*(s-.8+.1*log(u[wr]*u[wr]))*(p.x*v[wr].x+p.y*v[wr].y));
 __shared__ double4 vals[256];
 int tid=threadIdx.x;vals[tid]=val;__syncthreads();
 for(int h=128;h>0;h/=2){
    if(tid<h){auto b=vals[tid+h];vals[tid].x+=b.x;vals[tid].y+=b.y;vals[tid].z+=b.z;vals[tid].w+=b.w;}
    __syncthreads();
 }
 if(!tid)store[blockIdx.x]=vals[0];
}
int main(){
 int count; CK(cudaGetDeviceCount(&count));if(count!=1)return 4;
 double c[5]={1,0,0,0,0},s[5]={};CK(cudaMemcpyToSymbol(co,c,sizeof c));CK(cudaMemcpyToSymbol(si,s,sizeof s));
 int L=80,M=L*L*L,T=100,B=M/256;
 double *u,*p;double2 *v,*z;double4 *out;
 CK(cudaMalloc(&u,8ULL*M));CK(cudaMalloc(&p,8ULL*M));CK(cudaMalloc(&v,16ULL*M));CK(cudaMalloc(&z,16ULL*M));
 CK(cudaMalloc(&out,32ULL*B*(T+1)));vector<double4> buf(B*(T+1));
 for(double amp:{.06,.000006,0.})for(int b:{-2,0,2})for(double k:{.6,1.,1.4}){
    double phi=2*asin(.1*sqrt(.8-.1*log(.25)+4*pow(sin(k/2),2)));
    Spec a={L,L,M,0,b,0,.2,1.,k,0.,amp,cos(phi),sin(phi)};
    init<<<B,256>>>(a,u,p,v,z);
    for(int t=0;t<=T;t++){
       momentum<<<B,256>>>(a,v,z,u,out+t*B);
       evolve<<<B,256>>>(a,u,p,v,z,1.);swap(v,z);swap(u,p);
    }
    CK(cudaMemcpy(buf.data(),out,32ULL*B*(T+1),cudaMemcpyDeviceToHost));
    for(int t=0;t<=T;t++){
       double4 a={};for(int i=0;i<B;i++){auto q=buf[t*B+i];a.x+=q.x;a.y+=q.y;a.z+=q.z;a.w+=q.w;}
       printf("%.12g %d %.3g %d %.17g %.17g %.17g %.17g\n",amp,b,k,t,a.x,a.y,a.z,a.w);
    }
 }
}
'''
print(src)
