constexpr double C0=12*(1+K);
__device__ void edges(int i,int m,int n,int*o){
 int a=m*5,b=a*m,N=n*b,j=i/5,x=j%m,y=j/m%m,w=j/(m*m),z=i%5,h=x%5;
 o[0]=x==m-1?5-a:5;o[1]=x?-5:a-5;o[2]=(y==m-1?a-b:a)+(z+h)%5-z;o[3]=(y?-a:b-a)+(z+5-h)%5-z;
 o[4]=w==n-1?b-N:b;o[5]=w?-b:N-b;
 o[6]=x>=m-5?25-a:25;o[7]=x<5?a-25:-25;o[8]=y>=m-5?5*a-b:5*a;o[9]=y<5?b-5*a:-5*a;
 o[10]=w>=n-5?5*b-N:5*b;o[11]=w<5?N-5*b:-5*b;
}
__device__ double mean5(const double*x){
 return x[0]+.2*((x[1]-x[0])+(x[2]-x[0])+(x[3]-x[0])+(x[4]-x[0]));
}
__global__ void prepare(Config c,const double*u,double*lap){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*c.m*c.m*c.n)return;
 int o[12];edges(i,c.m,c.n,o);double f=0,q=u[i];
 #pragma unroll
 for(int k=0;k<12;k++)f+=(k<6?K:1.)*(u[i+o[k]]-q);
 lap[i]=f;
}
__global__ void fields(Config c,const double*u,double*prev,const double*lap,double*SW,double*M,double gam){
 int j=blockIdx.x*256+threadIdx.x;if(j>=c.m*c.m*c.n)return;
 int i=5*j;
 double U=mean5(u+i),D=mean5(lap+i),S=U+D/C0,v=0;
 #pragma unroll
 for(int k=0;k<5;k++){
    double w=u[i+k]-U,Lw=D-lap[i+k];
    v+=w*Lw;
    SW[i+k]=S*w;
    prev[i+k]=advance(u[i+k],prev[i+k],acc(u[i+k],lap[i+k])+gam*S*Lw);
 }
 M[j]=.2*v;
}
__global__ void finish(Config c,double*prev,const double*SW,const double*M,double gam){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*c.m*c.m*c.n)return;
 int o[12];edges(i,c.m,c.n,o);
 double s=SW[i],m=M[i/5],ls=0,lm=0;
 #pragma unroll
 for(int k=0;k<12;k++){
   ls+=(k<6?K:1.)*(s-SW[i+o[k]]);
   lm+=(k<6?K:1.)*(m-M[(i+o[k])/5]);
 }
 prev[i]+=.04*gam*(m-lm/C0+ls);
}
__device__ double maximum(double a){
 __shared__ double s[8];int j=threadIdx.x;
 for(int k=16;k;k/=2)a=fmax(a,__shfl_down_sync(0xffffffff,a,k));
 if(!(j%32))s[j/32]=a;
 __syncthreads();
 double b=j<8?s[j]:0.;
 if(j<32)for(int k=16;k;k/=2)b=fmax(b,__shfl_down_sync(0xffffffff,b,k));
 __syncthreads();return b;
}
__global__ void neutral(Config c,const double*u,const double*lap,const double*B,int tick,Row*parts){
 int w=blockIdx.y,m=c.m,j=blockIdx.x*256+threadIdx.x;
 Row row={};
 if(j<m*m){
  int i=5*(w*m*m+j),x=j%m,y=j/m;
  double U=mean5(u+i),d=mean5(lap+i),S=U+d/C0,bg=(x+y+w)%2?-B[tick+1]:B[tick+1],M=0,pk=0;
  for(int k=0;k<5;k++){M+=(u[i+k]-U)*(d-lap[i+k]);pk=fmax(pk,fabs(u[i+k]));}
  row.f[0]=U-bg;row.f[1]=(U-bg)*(U-bg);row.f[2]=.2*M;row.f[3]=S*S;
  row.f[4]=fabs(U-bg);row.f[5]=pk;row.f[6]=S;row.f[7]=-S;
 }
 for(int k=0;k<8;k++){
   double val=k<4?reduce(row.f[k]):maximum(row.f[k]);
   if(threadIdx.x==0)parts[w*gridDim.x+blockIdx.x].f[k]=val;
 }
}
__global__ void join(Row*parts,Row*out,int nb){
 int w=blockIdx.x;
 for(int k=0;k<8;k++){
   double v=0;
   for(int i=threadIdx.x;i<nb;i+=256)v=k<4?v+parts[w*nb+i].f[k]:fmax(v,parts[w*nb+i].f[k]);
   double val=k<4?reduce(v):maximum(v);
   if(threadIdx.x==0)out[w].f[k]=val;
 }
}
