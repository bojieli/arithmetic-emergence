__global__ void decompose(Config c,const double*u,const double*lap,double*W,double2*coeff){
 int j=blockIdx.x*256+threadIdx.x;if(j>=c.m*c.m*c.n)return;
 int i=5*j;
 double U=mean5(u+i),S=U+mean5(lap+i)/C0;
 double b=1./sqrt(1+(S/radius)*(S/radius));
 coeff[j]=make_double2(S*b,b*b*b);
 #pragma unroll
 for(int k=0;k<5;k++)W[i+k]=u[i+k]-U;
}
__global__ void bonds(Config c,const double*W,const double2*coeff,double*G,double2*M){
 int j=blockIdx.x*256+threadIdx.x;
 if(j>=c.m*c.m*c.n)return;
 double f[5]={},d=0.,b=coeff[j].x;
 int base=5*j,o[12];edges(base,c.m,c.n,o);
 int h=(j%c.m)%5;
 #pragma unroll
 for(int k=0;k<12;k++){
   int idx=(base+o[k])/5;
   double t=coeff[idx].x+b,wt=k<6?K:1.;
   #pragma unroll
   for(int z=0;z<5;z++){
     int zz=k==2?(z+h)%5:k==3?(z+5-h)%5:z;
     double dw=W[base+z]-W[idx*5+zz];
     d+=wt*dw*dw;
     f[z]+=wt*t*dw;
   }
 }
 double avg=mean5(f);
 #pragma unroll
 for(int z=0;z<5;z++)G[base+z]=f[z]-avg;
 M[j]=make_double2(.1*d,.1*d*coeff[j].y);
}
__global__ void applybond(Config c,const double*u,double*p,const double*lap,const double*G,const double2*M,double gamma){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*c.m*c.m*c.n)return;
 int o[12];edges(i,c.m,c.n,o);
 double b=M[i/5].y,lm=0;
 #pragma unroll
 for(int k=0;k<12;k++)lm+=(k<6?K:1.)*(b-M[(i+o[k])/5].y);
 p[i]=advance(u[i],p[i],acc(u[i],lap[i])+gamma*(G[i]+b-lm/C0));
}
