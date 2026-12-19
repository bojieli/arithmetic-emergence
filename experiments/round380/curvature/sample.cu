__global__ void sampleCross(const T*q,const T*p,const T*pp,T*dst,int N,double center,bool first){
 int n=blockIdx.x*blockDim.x+threadIdx.x;
 if(n>=9*27*5)return;
 int z=n%5,j=n/5%27,l=n/135;
 int dx=l==0?0:(l<=4?5*(l<=2?l-3:l-2):0);
 int dy=l<=4?0:5*(l<=6?l-7:l-6);
 int w=N/2+int(round(center))+j-13;
 int i=idx(N/2+dx,N/2+dy,z,w,N);
 dst[2*n]=q[i];dst[2*n+1]=first?p[i]:T(.5)*(p[i]+pp[i]);
}
