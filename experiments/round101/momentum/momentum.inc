struct Sums{double v[11];};
struct Sector{
 double x[5]; double r,i,m;
};
__device__ Sector sector(const double *u,int index,double bg){
 Sector s={};
 #pragma unroll
 for(int k=0;k<5;k++){
   double a=u[index+k]-bg;
   s.x[k]=a;s.m+=.2*a;
   s.r+=.4*cos(2*pi*k/5)*(u[index+k]-u[index]);
   s.i-=.4*sin(2*pi*k/5)*(u[index+k]-u[index]);
 }
 return s;
}
__device__ void add(Sums &s,Sector u,Sector p,Sector v,double f,int off,bool in,bool current){
 const Sector &a=current?p:u;
 double dot=0;
 #pragma unroll
 for(int k=0;k<5;k++)dot+=a.x[k]*v.x[k];
 s.v[off]+=f*dot;
 s.v[off+1]+=f*5*a.m*v.m;
 double pm=f*2.5*(a.r*v.r+a.i*v.i);
 s.v[off+2]+=pm;
 if(in)s.v[off+3]+=pm;
}
__global__ void measure(Config c,const double*u,const double*p,const double *B,int t,Sums*out){
 int m=c.m,n=c.n,w=blockIdx.x;
 Sums s={};
 for(int j=threadIdx.x;j<m*m;j+=256){
  int x=j%m,y=j/m,dx=min(x,m-x),dy=min(y,m-y);
  bool in=dx*dx+dy*dy<=95*95;
  int a=5*(w*m*m+j);
  double sign=(x+y+w)%2?-1.:1.;
  double bu=B[t+1]*sign,bp=B[t]*sign;
  Sector z=sector(u,a,bu),h=sector(p,a,bp);
  double J=2.5*(z.r*h.i-z.i*h.r)/dt;
  s.v[8]+=J;if(in)s.v[9]+=J;
  for(int k=0;k<5;k++)s.v[10]+=(z.x[k]-z.m)*(z.x[k]-z.m);
  #pragma unroll
  for(int l=0;l<2;l++){
   int d=l?5:1;
   for(int dir=-1;dir<=1;dir+=2){
    int b=5*(((w+n+dir*d)%n)*m*m+j);
    double f=dir/(4.*dt*d);
    add(s,z,h,sector(p,b,-bp),f,4*l,in,false);
    add(s,z,h,sector(u,b,-bu),-f,4*l,in,true);
   }
  }
 }
 for(int k=0;k<11;k++){
  double v=reduce(s.v[k]);if(!threadIdx.x)out[w].v[k]=v;
 }
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id;
 while(cin>>id>>c.m>>c.n>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b){
  for(double &v:c.cell)cin>>v;
  int N=5*c.m*c.m*c.n;
  Sums *out;double *u,*p,*B;
  OK(cudaMalloc(&u,8ULL*N));OK(cudaMalloc(&p,8ULL*N));
  OK(cudaMalloc(&B,8ULL*(c.steps+3)));
  OK(cudaMalloc(&out,sizeof(Sums)*c.n));
  vacuum<<<1,1>>>(B,c.steps);
  init<<<(N/5+255)/256,256>>>(c,u,p);
  vector<Sums> rows(c.n);
  for(int t=0;t<=c.steps;t++){
   if(t%8==0){
    measure<<<c.n,256>>>(c,u,p,B,t,out);
    OK(cudaMemcpy(rows.data(),out,c.n*sizeof(Sums),cudaMemcpyDeviceToHost));
    double cc=0,ss=0;
    for(int w=0;w<c.n;w++){
     cc+=cos(2*pi*w/c.n)*rows[w].v[10];ss+=sin(2*pi*w/c.n)*rows[w].v[10];
    }
    double center=c.n*atan2(ss,cc)/(2*pi);
    Sums total={};
    for(int w=0;w<c.n;w++){
     bool core=abs(.2*remainder(w-center,double(c.n)))<=19.+1.e-10;
     for(int k=0;k<11;k++)if(core||(k!=3&&k!=7&&k!=9))total.v[k]+=rows[w].v[k];
    }
    cout<<id<<" "<<t<<" "<<.2*center;
    for(double x:total.v)cout<<" "<<.008*x;
    cout<<"\n";
   }
   if(t<c.steps)evolve<false><<<(N+255)/256,256>>>(c.m,c.n,u,p,B,t,nullptr);
   swap(u,p);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());
  cerr<<id<<" completed\n";cout.flush();
  for(double*v:{u,p,B})OK(cudaFree(v));
  OK(cudaFree(out));
 }
}
