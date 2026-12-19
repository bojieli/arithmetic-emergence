__global__ void neutral(double*u,double*p,Model m,double time,double*res){
  __shared__ double V[3][256];int tid=threadIdx.x;
  double a=0,b=0,c=0;
  for(int i=tid;i<4096;i+=256){
     int l=0;double w=0;
     for(int j=2;j>=0;j--){
        double ctr=m.v*time*direction(m.axis,j)/m.h;
        int x=(int)round(ctr)+((i>>(4*j))&15)-8;
        w+=sq(m.h*(x-ctr));l=l*m.M+(x+m.M)%m.M;
     }
     if(w<1.44){
        double mu=0,mv=0;
        for(int z=0;z<P;z++){mu+=u[P*l+z];mv+=p[P*l+z];}
        double weight=sq(1-w/1.44);
        a+=weight*mu;b+=weight*mv;c+=weight*P;
     }
  }
  V[0][tid]=a;V[1][tid]=b;V[2][tid]=c;
  for(int s=128;s;s/=2){__syncthreads();if(tid<s)for(int j=0;j<3;j++)V[j][tid]+=V[j][tid+s];}
  if(tid==0){res[0]=V[0][0]/V[2][0];res[1]=V[1][0]/V[2][0];}
}
