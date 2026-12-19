struct Four {double v[4];};
__global__ void field(int n,const double*x,const double*y,double*S){
 int h=n/2+1,i=blockIdx.x*256+threadIdx.x;
 if(i>=h*h*h)return;
 int a=i%h,b=i/h%h,c=i/(h*h);
 double z=.25*(x[i]-y[i]);
 for(int k=-5;k<=5;k+=(k==-5?4:k==-1?2:4)){
  int X=idx(a+k,b,c,n),Y=idx(a,b+k,c,n),W=idx(a,b,c+k,n);
  z+=.5*(abs(k)==1?K:1.)/C*((x[X]-y[X])+(x[Y]-y[Y])+(x[W]-y[W]));
 }
 S[i]=z;
}
__global__ void products(Config c,const double*b,const double*S,const double*x,const double*y,Four*part){
 int m=c.m,i=blockIdx.x*256+threadIdx.x;Four row={};
 if(i<m*m*m){
  int X=i%m-c.bx,Y=i/m%m,W=i/(m*m)-c.bw;
  int l=idx(X,Y,W,m);
  row.v[0]=b[i];row.v[1]=b[i]*S[l];
  row.v[2]=b[i]*.5*(S[idx(X+5,Y,W,m)]-S[idx(X-5,Y,W,m)]);
  row.v[3]=b[i]*.5*(x[l]-y[l]);
 }
 for(int j=0;j<4;j++){
  double a=reduce(row.v[j]);if(!threadIdx.x)part[blockIdx.x].v[j]=a;
 }
}
__global__ void sumFour(Four*part,Four*out,int nb){
 int i=threadIdx.x;
 for(int j=0;j<4;j++){
  double a=0;for(int k=i;k<nb;k+=256)a+=part[k].v[j];
  double v=reduce(a);if(!i)out->v[j]=v;
 }
}
using Z=double2;
__device__ double dot(Z a,Z b){return a.x*b.x+a.y*b.y;}
__device__ double cross(Z a,Z b){return a.x*b.y-a.y*b.x;}
__device__ Z harmonic(const double*u,int i,int r){
 Z z={};
 #pragma unroll
 for(int k=1;k<5;k++){
  double a=.4*(u[5*i+k]-u[5*i]),t=2*pi*r*k/5;
  z.x+=a*cos(t);z.y-=a*sin(t);
 }
 return z;
}
__global__ void overlap(int m,const double*u0,const double*p0,const double*u1,const double*p1,const double*u2,const double*p2,Row*part){
 int i=blockIdx.x*256+threadIdx.x;
 Row row={};
 if(i<m*m*m){
  int x=i%m,ip=i+(x>=m-5?5-m:5),im=i+(x<5?m-5:-5);
  for(int r=1;r<=2;r++){
   double*t=row.f+20*(r-1);Z z0={},y0={};
   #pragma unroll
   for(int j=0;j<3;j++){
    const double*u=j==0?u0:j==1?u1:u2;const double*p=j==0?p0:j==1?p1:p2;
    Z z=harmonic(u,i,r),y=harmonic(p,i,r),a=harmonic(u,ip,r),b=harmonic(u,im,r);
    if(j==0){z0=z;y0=y;}
    t[6*j]=cross(z,y)/dt;
    t[6*j+1]=.5*(dot(a,y)-dot(b,y))/dt;
    t[6*j+2]=(cross(z0,y)-cross(y0,z))/(2*dt);
    t[6*j+3]=(dot(y0,z)-dot(z0,y))/(2*dt);
    t[6*j+4]=t[6*j]*cos(2*pi*x/m);t[6*j+5]=t[6*j]*sin(2*pi*x/m);
   }
  }
 }
 for(int k=0;k<40;k++){double v=reduce(row.f[k]);if(!threadIdx.x)part[blockIdx.x].f[k]=v;}
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);Config c;int id;
 while(cin>>id>>c.m>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b>>c.ramp>>c.hold>>c.bg>>c.j>>c.bx>>c.bw){
  c.n=c.m;c.scale=c.width/9.6;
  for(double &x:c.cell)cin>>x;
  cin>>c.target>>c.q2>>c.v2>>c.a2>>c.b2;
  for(double &x:c.cell2)cin>>x;
  cin>>c.gamma>>c.strength;
  int n=c.n,m=n/2+1,L=m*m*m,N=n*n*n,nb=(N+255)/256,blocks=(L+255)/256;
  Row *part,*out;Four *pieces,*sums;
  double *u[3],*p[3],*src[3],*bu[3],*bp[3],*bs[3],*b=nullptr,*T=nullptr,*a=nullptr,*S=nullptr;
  OK(cudaMalloc(&part,sizeof(Row)*nb));OK(cudaMalloc(&out,sizeof(Row)*(1+c.steps/8)));
  if(c.gamma!=0){
   OK(cudaMalloc(&b,8ULL*N));OK(cudaMalloc(&T,40ULL*N));OK(cudaMalloc(&a,40ULL*N));
   OK(cudaMalloc(&S,8ULL*L));OK(cudaMalloc(&pieces,sizeof(Four)*nb));OK(cudaMalloc(&sums,sizeof(Four)*(c.steps+1)));
  }
  double norm=0.;
  for(int x=-50;x<=50;x++)for(int y=-50;y<=50;y++)for(int z=-50;z<=50;z++){
   double q=.04*(x*x+y*y+z*z);if(q<=64*c.scale*c.scale)norm+=.008*exp(-q/(5.12*c.scale*c.scale));
  }
  for(int i=0;i<3;i++){
   OK(cudaMalloc(&u[i],40ULL*N));OK(cudaMalloc(&p[i],40ULL*N));OK(cudaMalloc(&src[i],8ULL*N));
   for(double** v:{&bu[i],&bp[i],&bs[i]})OK(cudaMalloc(v,8ULL*L));
   double j=i==0?0:i==1?c.strength:-c.strength;
   start<<<blocks,256>>>(n,c.bg,j,norm,c.scale,bu[i],bp[i],bs[i]);
   for(int t=-c.ramp-c.hold;t<0;t++){
    double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
    relax<<<blocks,256>>>(n,bu[i],bp[i],bs[i],level);swap(bu[i],bp[i]);
   }
   init<<<nb,256>>>(c,u[i],p[i],bu[i],bp[i],bs[i],src[i]);
  }
  for(int t=0;t<=c.steps;t++){
   if(t%8==0){
    overlap<<<nb,256>>>(n,u[0],p[0],u[1],p[1],u[2],p[2],part);
    collapse<<<1,256>>>(part,out+t/8,nb);
   }
   for(int i=0;i<3;i++){
    if(c.gamma!=0){
     prepare<<<nb,256>>>(n,c.gamma,u[i],src[i],b,T,a);
     if(i==0){
      field<<<blocks,256>>>(n,bu[1],bu[2],S);
      products<<<nb,256>>>(c,b,S,bu[1],bu[2],pieces);
      sumFour<<<1,256>>>(pieces,sums+t,nb);
      for(int j=1;j<3;j++){relax<<<blocks,256>>>(n,bu[j],bp[j],bs[j],1.);swap(bu[j],bp[j]);}
     }
     advance_coupled<<<nb,256>>>(n,c.gamma,u[i],p[i],b,T,a);
    }else evolve<false><<<(5*N+255)/256,256>>>(n,n,u[i],p[i],src[i],t,nullptr);
    swap(u[i],p[i]);
   }
  }
  vector<Row> data(1+c.steps/8);vector<Four> source(c.steps+1);
  OK(cudaMemcpy(data.data(),out,sizeof(Row)*data.size(),cudaMemcpyDeviceToHost));
  if(c.gamma!=0)OK(cudaMemcpy(source.data(),sums,sizeof(Four)*source.size(),cudaMemcpyDeviceToHost));
  for(int t=0;t<=c.steps;t++){
   cout<<id<<" "<<t;
   for(double v:source[t].v)cout<<" "<<v;
   if(t%8==0)for(double v:data[t/8].f)cout<<" "<<v;
   cout<<"\n";
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cerr<<id<<" completed\n";cout.flush();
  for(int i=0;i<3;i++)for(double*v:{u[i],p[i],src[i],bu[i],bp[i],bs[i]})OK(cudaFree(v));
  for(double*v:{b,T,a,S})if(v)OK(cudaFree(v));OK(cudaFree(part));OK(cudaFree(out));
  if(c.gamma!=0){OK(cudaFree(pieces));OK(cudaFree(sums));}
 }
}
