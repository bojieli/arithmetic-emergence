struct Data{double I,Q,P;Z u,p;};
__device__ __forceinline__ Data obs(Config r,int i,const Z*u,const Z*p,const Z*S,double g,double gp){
 Z f=force<true,false>(r,i,u,S,nullptr);
 Z U=(1./g)*u[i],V=(1./r.h)*(gp*u[i]-g*p[i])+(.5*r.h*g/(r.e*r.e))*f;
 return Data{norm2(U),-(bar(U)*V).y,norm2(V),U,V};
}
__global__ void profile(Config r,const Z*u,const Z*p,const double*q,const Z*S,Row*part,double g,double gp){
 int a=blockIdx.y,tile=blockIdx.x*8+threadIdx.x/32,lane=threadIdx.x%32,n=r.m/5;
 int x=tile%n*5+lane%5-2,y=tile/n*5+lane/5-2;
 Row row={};Z sumU={},sumP={};
 if(tile<n*n&&lane<25){
   int i=(a*r.m+(y+r.m)%r.m)*r.m+(x+r.m)%r.m;
   auto w=obs(r,i,u,p,S,g,gp);
   row.y[0]=w.I;row.y[1]=w.Q;row.y[2]=w.P;row.y[3]=fmax(0.,-w.Q);
   row.y[4]=q[i];row.y[5]=q[i]*q[i];
   row.y[7]=(bar(u[i])*p[i]).y/r.h;
   row.y[8]=fabs(q[i])+sqrt(norm2(u[i]));row.y[9]=fabs(q[i]);
   double a0=y%5?chi:1.;
   sumU=a0*w.u;sumP=a0*w.p;
 }
 for(int k=16;k;k/=2){
   sumU.x+=__shfl_down_sync(0xffffffff,sumU.x,k);
   sumU.y+=__shfl_down_sync(0xffffffff,sumU.y,k);
   sumP.x+=__shfl_down_sync(0xffffffff,sumP.x,k);
   sumP.y+=__shfl_down_sync(0xffffffff,sumP.y,k);
 }
 if(!lane)row.y[6]=-(bar(sumU)*sumP).y/(5*(1+4*chi*chi));
 #pragma unroll 1
 for(int k=0;k<F;k++){
   double v=reduce(row.y[k],k>=F-2);
   if(threadIdx.x==0)part[a*gridDim.x+blockIdx.x].y[k]=v;
 }
}
__global__ void ball(Config r,const Z*u,const Z*p,const Z*S,Row*part,double g,double gp,int4 centers,int cp){
 int a=blockIdx.y,j=blockIdx.x*256+threadIdx.x;
 int radius=20*r.d,side=2*radius+1,m=r.m;
 Row row={};
 int x=j%side-radius,y=j/side%side-radius,w=j/(side*side)-radius;
 if(x*x+y*y+w*w<=radius*radius){
   int mid=a==0?centers.x:a==1?centers.y:a==2?centers.z:a==3?centers.w:cp;
   int i=((w+mid+m)%m*m+(y+m)%m)*m+(x+m)%m;
   auto z=obs(r,i,u,p,S,g,gp);
   row.y[0]=z.I;row.y[1]=z.Q;row.y[2]=z.P;row.y[3]=fmax(0.,-z.Q);
 }
 for(int k=0;k<F;k++){
   double v=reduce(row.y[k],false);
   if(threadIdx.x==0)part[a*gridDim.x+blockIdx.x].y[k]=v;
 }
}
__global__ void signal(Config r,const Z*u,Z*out,double g){
 int a=blockIdx.x*256+threadIdx.x,m=r.m;if(a>=m)return;
 Z z{};
 for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){
   int i=(a*m+(y+m)%m)*m+(x+m)%m;
   z=z+(y?chi:1.)*u[i];
 }
 out[a]=(1./(5*(1+4*chi*chi)*g))*z;
}
