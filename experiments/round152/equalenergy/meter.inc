__global__ void meter(const double*q,const double*p,double*value){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double s=0;
 double fp=-.8+.2*log(A);
 for(unsigned z=0;z<5;z++){
   double a=q[k+z*V],b=p[k+z*V];
   s+=25*(a-b)*(a-b)+a*(L<true>(q,x,y,w,z)-fp*a);
 }
 value[k]=.0008*s;
}
