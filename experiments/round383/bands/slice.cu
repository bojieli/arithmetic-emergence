__global__ void snapshot(T*q,T*p,T*pp,T*out,int N,int center,int r){
 int id=blockIdx.x*blockDim.x+threadIdx.x;
 if(id>=1000000)return;
 int x=N/2-50+id/10000,y=N/2-50+id/100%100,w=N/2-50+id%100+center;
 T u=0,v=0,a=0,b=0;
 for(int z=0;z<5;z++){
   int i=idx(x,y,z,w,N),j=2*r*z%5;
   T h=q[i]*T(.2),s=(p[i]+pp[i])*T(.1);
   u+=h*T(cs[j]);v-=h*T(sn[j]);a+=s*T(cs[j]);b-=s*T(sn[j]);
 }
 out[4*id]=u;out[4*id+1]=v;out[4*id+2]=a;out[4*id+3]=b;
}
