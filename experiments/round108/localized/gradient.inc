constexpr double C=12*(1+K);
__device__ void around(int i,int m,int o[12],int shift[12]){
 int d=m*m,l=m*d,x=i%m,y=(i/m)%m,w=i/d;
 o[0]=x==m-1?1-m:1;o[1]=x?-1:m-1;o[2]=y==m-1?m-d:m;o[3]=y?-m:d-m;
 o[4]=w==m-1?d-l:d;o[5]=w?-d:l-d;
 o[6]=x>=m-5?5-m:5;o[7]=x<5?m-5:-5;o[8]=y>=m-5?5*m-d:5*m;o[9]=y<5?d-5*m:-5*m;
 o[10]=w>=m-5?5*d-l:5*d;o[11]=w<5?l-5*d:-5*d;
 for(int j=0;j<12;j++)shift[j]=j==2?x%5:j==3?5-x%5:0;
}
// L is the positive weighted difference operator. For each visible cell compute
// b=P(w Lw), T=S w and the local acceleration before the two outer stencils.
__global__ void prepare(int m,double gamma,const double*u,const double*source,double*b,double*T,double*a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=m*m*m)return;
 int o[12],shift[12];around(i,m,o,shift);
 double q[5],lap[5]={},mean=0,dl=0;
 #pragma unroll
 for(int k=0;k<5;k++){q[k]=u[5*i+k];mean+=q[k];}
 mean*=.2;
 #pragma unroll
 for(int j=0;j<12;j++){
  double w=j<6?K:1.;
  #pragma unroll
  for(int k=0;k<5;k++)lap[k]+=w*(q[k]-u[5*(i+o[j])+(k+shift[j])%5]);
 }
 #pragma unroll
 for(int k=0;k<5;k++)dl+=lap[k];
 dl*=.2;
 double S=mean-dl/C,B=0;
 #pragma unroll
 for(int k=0;k<5;k++){
  double w=q[k]-mean,lw=lap[k]-dl;
  B+=w*lw;T[5*i+k]=S*w;
  a[5*i+k]=acc(q[k],-lap[k])+source[i]+gamma*S*lw;
 }
 b[i]=.2*B;
}
__global__ void advance_coupled(int m,double gamma,const double*u,double*p,const double*b,const double*T,const double*a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=m*m*m)return;
 int o[12],shift[12];around(i,m,o,shift);
 double t[5],lt[5]={},lb=0,avg=0;
 #pragma unroll
 for(int k=0;k<5;k++)t[k]=T[5*i+k];
 #pragma unroll
 for(int j=0;j<12;j++){
  double w=j<6?K:1.;
  lb+=w*(b[i]-b[i+o[j]]);
  #pragma unroll
  for(int k=0;k<5;k++)lt[k]+=w*(t[k]-T[5*(i+o[j])+(k+shift[j])%5]);
 }
 #pragma unroll
 for(int k=0;k<5;k++)avg+=lt[k];
 avg*=.2;
 double db=b[i]-lb/C;
 #pragma unroll
 for(int k=0;k<5;k++){
  int pos=5*i+k;
  double acceleration=a[pos]+gamma*(db+lt[k]-avg);
  p[pos]=advance(u[pos],p[pos],acceleration);
 }
}
__global__ void accumulate_field(int L,int step,const double*x,const double*y,double*field){
 int i=blockIdx.x*256+threadIdx.x;
 if(i<L)field[i]=(step?field[i]:0.)+(x[i]-y[i])/16.;
}
