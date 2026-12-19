__global__ void moment(const double*x,const double*v,double h,int R,int Z,double*stats){
 int idx=blockIdx.x*blockDim.x+threadIdx.x;
 int i=idx/Z,j=idx%Z;
 if(i>=R||j>=Z)return;
 int S=R*Z;
 double q1=0,q2=0,rr=0,z=(j-Z/2)*h;
 const double s1[5]={0.,.9510565162951535,.5877852522924731,-.5877852522924731,-.9510565162951535};
 const double s2[5]={0.,.5877852522924731,-.9510565162951535,.9510565162951535,-.5877852522924731};
 if(i*h<150&&fabs(z)<150){
 #pragma unroll
 for(int u=0;u<5;u++){
   #pragma unroll
   for(int k=0;k<5;k++){
    double a=0,b=0;
    #pragma unroll
    for(int l=0;l<5;l++){
       double val=x[(5*u+l)*S+idx];a+=s1[(k+5-l)%5]*val;b+=s2[(k+5-l)%5]*val;
    }
    q1+=a*.2*v[(5*u+k)*S+idx];q2+=b*.4*v[(5*u+k)*S+idx];rr+=b*b*.16;
   }
 }
 }
 double I=(q2-4*q1)*(i?i:1./12.);
 double vals[6]={I,I*z,I*z*z,I*(i*h)*(i*h),q2*(i?i:1./12.),q1*(i?i:1./12.)};
 for(int k=0;k<6;k++){
    double t=vals[k];
    for(int a=16;a>0;a/=2)t+=__shfl_down_sync(0xffffffff,t,a);
    if(!(threadIdx.x%32))atomicAdd(stats+k,t);
 }
}
