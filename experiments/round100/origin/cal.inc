__device__ double readval(double z,double scale){return scale?nearbyint(z*scale)/scale:z;}
__device__ void columns(const double*b,int B,int i,int t,double scale,double&u0,double&v0){
 int n=1+13*(t+1);
 double u=readval(b[n*B+i],scale),a=readval(b[(t==-1?0:n-13)*B+i],scale),c=readval(b[(t==1?40:n+13)*B+i],scale);
 double lap[2]={};
 for(int k=0;k<6;k++){
  int j=n+1+(k<3?k:k+3);
  lap[k/3]+=(readval(b[j*B+i],scale)-u)+(readval(b[(j+3)*B+i],scale)-u);
 }
 u0=(c-u)+(a-u)-h*h*(lap[1]+force(u));v0=h*h*lap[0];
}
__device__ double dot(const double*x,const double*y,int n,double*tmp){
 int k=threadIdx.x;
 double s=0;
 for(int j=k;j<n;j+=T)s+=x[j]*y[j];
 __syncthreads();tmp[k]=s;
 for(int r=T/2;r;r>>=1){
   __syncthreads();if(k<r)tmp[k]+=tmp[k+r];
 }
 __syncthreads();
 return tmp[0];
}
__device__ void sub(double*x,double v,const double*y,int n){
 for(int j=threadIdx.x;j<n;j+=T)x[j]-=v*y[j];
 __syncthreads();
}
__device__ double scaleof(int a){return a==0?0.:a==1?1e12:1e11;}
__global__ void fit(const double*b,int P,double*matrix,double*out){
 int m=blockIdx.x,k=threadIdx.x,B=6*M*P,n=2*(M/5)*(P/10);
 double scale=scaleof(m);
 double *u=matrix+6*n*m,*v=u+n,*s=v+n,*t=s+n,*w=t+n,*z=w+n;
 __shared__ double tmp[T];
 for(int j=k;j<n;j+=T){
   int i=6*(10*(j/(2*(M/5)))*M+5*((j/2)%(M/5)))+4+j%2;
   columns(b,B,i,0,scale,u[j],v[j]);columns(b,B,i,1,scale,s[j],t[j]);
   z[j]=t[j];w[j]=u[j];
 }
 __syncthreads();
 double v2=dot(v,v,n,tmp);
 sub(z,dot(z,v,n,tmp)/v2,v,n);
 double z2=dot(z,z,n,tmp);
 for(int l=0;l<2;l++){
   sub(w,dot(w,v,n,tmp)/v2,v,n);
   if(z2>1e-20)sub(w,dot(w,z,n,tmp)/z2,z,n);
 }
 double w2=dot(w,w,n,tmp);
 // Common preliminary gain removes a large contribution before the ratio.
 double g=dot(u,v,n,tmp)/v2;
 sub(s,g,t,n);sub(u,g,v,n);
 double r=1;
 if(w2>1e-20){
  double c=dot(w,s,n,tmp);double d=dot(w,u,n,tmp);r=c/d;
 }
 sub(t,r,v,n);sub(s,r,u,n);
 double t2=dot(t,t,n,tmp);
 double delta=t2>1e-20?dot(t,s,n,tmp)/t2:0;
 sub(s,delta,t,n);
 double err=sqrt(dot(s,s,n,tmp)/n);
 if(k==0){
    double*p=out+m*(P+5);
    p[0]=g+delta;p[1]=r;p[2]=err;p[3]=sqrt(w2/n);p[4]=sqrt(t2/n);
 }
}
__global__ void applyfit(const double*b,int P,double*out){
 __shared__ double tmp[T];
 int m=blockIdx.y,w=blockIdx.x,k=threadIdx.x,B=6*M*P;
 double scale=scaleof(m);
 double*row=out+m*(P+5);
 double val=0;
 for(int j=k;j<4*M;j+=T){
   int i=6*(w*M+j/4)+j%4;
   double u,v,s,t;columns(b,B,i,0,scale,u,v);columns(b,B,i,1,scale,s,t);
   double R=(s-row[0]*t)-row[1]*(u-row[0]*v);
   double S=readval(b[27*B+i],scale);
   val+=fabs(S)/35.20998364864988*R*(1-2.5*R/(h*h*S));
 }
 tmp[k]=val;
 for(int r=T/2;r;r>>=1){
   __syncthreads();if(k<r)tmp[k]+=tmp[k+r];
 }
 if(!k)row[5+w]=tmp[0];
}
