struct Reading{double e,j,var;};
__global__ void meter(int N,const double*q,const double*p,const double*u,Reading* out){
 int w=blockIdx.x%N, k=blockIdx.x/N, tid=threadIdx.x;
 double E=0,J=0,V=0;
 int base=(k*N+w)*625;
 for(int xy=tid;xy<125;xy+=128){
  int x=xy/25,y=xy%25;
  double U=0,P=0;
  for(int z=0;z<5;z++){
   int i=base+xy*5+z;
   U+=q[i]/5;P+=(u[i]-p[i])/(10*dt);
  }
  for(int z=0;z<5;z++){
   int i=base+xy*5+z;
   double s=q[i],v=(u[i]-p[i])/(2*dt);
   E+=.5*(v*v+s*s*(1.1-.1*log(fmax(s*s,1e-100))));
   V+=(s-U)*(s-U)+(v-P)*(v-P);
   for(int sign=-1;sign<=1;sign+=2){
    double dx=q[base+((x+sign+5)%5*25+y)*5+z]-s;
    double dy=q[base+(x*25+(y+sign+25)%25)*5+(z+sign*x+5)%5]-s;
    double Y=q[base+(x*25+(y+sign*5+25)%25)*5+z]-s;
    E+=.0625*(dx*dx+dy*dy)+.25*Y*Y;
    for(int h=1;h<=5;h+=4){
     int l=i+625*((w+sign*h+N)%N-w);
     double delta=q[l]-s,K=h==1?.25:D;
     E+=.25*K*delta*delta;
     if(sign>0)J-=.5*K*delta*(v+(u[l]-p[l])/(2*dt))*h*dt;
    }
   }
  }
 }
 __shared__ Reading r[128];
 r[tid]={E,J,V};__syncthreads();
 for(int d=64;d;d/=2){
   if(tid<d){r[tid].e+=r[tid+d].e;r[tid].j+=r[tid+d].j;r[tid].var+=r[tid+d].var;}
   __syncthreads();
 }
 if(!tid)out[blockIdx.x]=r[0];
}
