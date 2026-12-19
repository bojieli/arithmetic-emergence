__global__ void force(const double*S,double*src){
 int id=blockIdx.x*BS+threadIdx.x;if(id>=NF)return;
 int x=id%M,y=id/M%n,w=id/A+5;
 double z=S[id+5*A],inv=rsqrt(1.+z*z),b=z*inv;
 double F=0.,E=0.;
 #pragma unroll
 for(int axis=0;axis<3;axis++){
  double kr=axis==1?Kx:K;
  #pragma unroll
  for(int k=0;k<4;k++){
   int j=k==0?1:k==1?-1:k==2?5:-5;
   double weight=k<2?kr:1+K0-kr;
   double r=S[neighbor(id+5*A,x,y,w,axis,j)],dz=z-r;
   F+=weight*(b+r*rsqrt(1.+r*r))*dz;
   E+=.5*weight*dz*dz;
  }
 }
 src[id]=gamma0*(F+inv*inv*inv*E)-z*z*z*z*z/(d*d*d*d);
}
