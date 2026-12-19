__global__ void decompose(Config c,const double*u,const double*lap,double*W,double2*coeff){
 int j=blockIdx.x*256+threadIdx.x;if(j>=c.m*c.m*c.n)return;
 int i=5*j;
 double U=mean5(u+i),D=mean5(lap+i),S=U+D/C0;
 coeff[j]=make_double2(S,0.);
 #pragma unroll
 for(int k=0;k<5;k++)W[i+k]=(u[i+k]-U)+radius*(lap[i+k]-D)/C0;
}
__global__ void bonds(Config c,const double*W,const double2*coeff,double*G,double2*M){
 int j=blockIdx.x*256+threadIdx.x;
 if(j>=c.m*c.m*c.n)return;
 double f[5]={},l[5]={},b=coeff[j].x;
 int base=5*j,o[12];edges(base,c.m,c.n,o);
 int h=(j%c.m)%5;
 #pragma unroll
 for(int k=0;k<12;k++){
   int idx=(base+o[k])/5;
   double t=coeff[idx].x,wt=k<6?K:1.;
   #pragma unroll
   for(int z=0;z<5;z++){
     int zz=k==2?(z+h)%5:k==3?(z+5-h)%5:z;
     double x=W[base+z],y=W[idx*5+zz];
     l[z]+=wt*(x-y);
     f[z]+=wt*(b*x-t*y);
   }
 }
 double d=0.;
 #pragma unroll
 for(int z=0;z<5;z++){d+=W[base+z]*l[z];f[z]+=b*l[z];}
 double avg=mean5(f);
 #pragma unroll
 for(int z=0;z<5;z++)G[base+z]=f[z]-avg;
 M[j]=make_double2(0.,.2*d);
}
__global__ void applybond(Config c,const double*u,double*p,const double*lap,const double*G,const double2*M,double gamma){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*c.m*c.m*c.n)return;
 int o[12];edges(i,c.m,c.n,o);
 double b=M[i/5].y+radius*G[i],lm=0;
 #pragma unroll
 for(int k=0;k<12;k++)lm+=(k<6?K:1.)*(b-M[(i+o[k])/5].y-radius*G[i+o[k]]);
 p[i]=advance(u[i],p[i],acc(u[i],lap[i])+gamma*(G[i]+M[i/5].y-lm/C0));
}
