// The neutral source derivative is independent of the wave and of gamma.
__global__ void respond(int n,const double*u,double*p,double*S,const double*src,double level,double f){
 int m=n/2+1,i=blockIdx.x*256+threadIdx.x;if(i>=m*m*m)return;
 int x=i%m,y=i/m%m,w=i/(m*m);
 double q=u[i],lap=0;
 for(int k=-5;k<=5;k+=(k==-5?4:k==-1?2:4)){
  double a=abs(k)==1?K:1.;
  lap+=a*((u[idx(x+k,y,w,n)]-q)+(u[idx(x,y+k,w,n)]-q)+(u[idx(x,y,w+k,n)]-q));
 }
 S[i]=q+lap/C;
 p[i]=2*q-p[i]+.04*(f*q+lap+src[i]*level);
}
using Z=double2;
__device__ Z rot(Z v,double a,double b){return make_double2(a*v.x-b*v.y,a*v.y+b*v.x);}
__device__ Z times(double a,Z v){return make_double2(a*v.x,a*v.y);}
__device__ Z add(Z v,Z z){return make_double2(v.x+z.x,v.y+z.y);}
__device__ Z sub(Z v,Z z){return make_double2(v.x-z.x,v.y-z.y);}
__device__ double dot(Z v,Z z){return v.x*z.x+v.y*z.y;}
__device__ double cross(Z v,Z z){return v.x*z.y-v.y*z.x;}
__global__ void pulse(Config c,Z*u,Z*p){
 int i=blockIdx.x*256+threadIdx.x,m=c.m,N=m*m*m;
 if(i>=N)return;
 int x=i%m,y=i/m%m,w=i/(m*m),W=w>m/2?w-m:w;
 double X=.2*min(x,m-x),Y=.2*min(y,m-y),z=.2*W;
 double g=c.eps*c.cell[x%5],s=2*c.width*c.width;
 double a=g*exp(-(X*X+Y*Y+z*z)/s),d=z+.2*c.v;
 double b=g*exp(-(X*X+Y*Y+d*d)/s);
 double phi=c.q*W;
 u[i]=make_double2(a*cos(phi),a*sin(phi));p[i]=rot(make_double2(b*cos(phi),b*sin(phi)),c.a,c.b);
 u[i+N]=p[i+N]=u[i+2*N]=p[i+2*N]=make_double2(0.,0.);
}
__global__ void variation(Config c,const double*base,const double*S,const Z*u,Z*p,int tick,double U,double f,Row*part){
 int i=blockIdx.x*256+threadIdx.x,m=c.m,N=m*m*m;
 Row row={};double* t=row.f;
 if(i<N){
  int x=i%m,y=i/m%m,w=i/(m*m),X=x-c.bx,W=w-c.bw;
  int o[12],shift[12];around(i,m,o,shift);
  int l=idx(X,y,W,m);double a=S[l],base1=.2*base[l]/(((x+y+w)&1)?-U:U);
  double co=cos(2*pi*c.r*(x%5)/5),si=sin(2*pi*c.r*(x%5)/5);
  Z z[3]={u[i],u[i+N],u[i+2*N]},prev[3]={p[i],p[i+N],p[i+2*N]};
  double ap=S[idx(X+5,y,W,m)],am=S[idx(X-5,y,W,m)];
  Z zp=u[i+o[6]],zm=u[i+o[7]];
  Z bz=times(.5,sub(zp,zm)),comm=times(.5,sub(times(ap-a,zp),times(am-a,zm)));
  double action[3];action[0]=cross(z[0],prev[0])/dt;
  Z Lz={},LSz={};
  #pragma unroll 1
  for(int r=0;r<3;r++){
   int pos=i+r*N;Z q=z[r],accum={};
   #pragma unroll
   for(int j=0;j<12;j++){
    Z v=u[pos+o[j]];
    if(j==2)v=rot(v,co,si);
    if(j==3)v=rot(v,co,-si);
    double b=j<6?K:1.;
    accum=add(accum,times(b,sub(q,v)));
    if(r==0){
     int h=j<6?1:5;if(j&1)h=-h;
     int axis=(j%6)/2;
     double y0=S[idx(X+(axis==0?h:0),y+(axis==1?h:0),W+(axis==2?h:0),m)];
     LSz=add(LSz,times(b,sub(times(a,q),times(y0,v))));
    }
   }
   Z force=sub(times(f,q),accum);
   if(r==0)Lz=accum;
   if(r==1)force=add(force,times(c.gamma,add(times(a,Lz),LSz)));
   if(r==2)force=add(force,times(base1,z[0]));
   p[pos]=add(sub(times(2.,q),prev[r]),times(.04,force));
   if(r>0){
    Z by=times(.5,sub(u[pos+o[6]],u[pos+o[7]]));
    action[r]=(cross(q,prev[0])+cross(z[0],prev[r]))/dt;
    t[r+2]=(dot(z[0],prev[r])-dot(prev[0],q))/(2*dt);
    t[r+4]=(dot(by,prev[0])+dot(bz,prev[r]))/dt;
   }
   t[r]=action[r];
  }
  double H=dot(z[0],Lz),G=.5*(ap-am);
  t[7]=H;t[8]=a*H;t[9]=dot(comm,Lz);t[10]=G*H;t[11]=action[0]*a;t[12]=action[0]*G;
  t[37]=dot(bz,prev[0])/dt;
  t[38]=.5*base1*dot(z[0],z[0]);t[39]=-base1*dot(bz,z[0]);
  if(tick%8==0){
   double X0=2*pi*x/m,W0=2*pi*w/m,d=.2*remainder(w-c.target*tick,double(m));
   double R=.2*min(x,m-x),Y=.2*min(y,m-y),k=c.q/.2;
   double wide=exp(-.5*(R*R+Y*Y+d*d)/(c.width*c.width))*c.cell[x%5];
   double thin=(y==0&&min(x,m-x)<=2)?exp(-.5*d*d/.1225)*c.cell[x%5]:0.;
   for(int r=0;r<3;r++){
    t[13+2*r]=action[r]*cos(X0);t[14+2*r]=action[r]*sin(X0);
    Z g=rot(z[r],cos(k*d),-sin(k*d));
    t[19+2*r]=wide*g.x;t[20+2*r]=wide*g.y;
    t[25+2*r]=thin*g.x;t[26+2*r]=thin*g.y;
    t[31+2*r]=action[r]*cos(W0);t[32+2*r]=action[r]*sin(W0);
   }
  }
 }
 for(int j=0;j<40;j++){
  double s=reduce(t[j]);if(!threadIdx.x)part[blockIdx.x].f[j]=s;
 }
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
  Config cfg[2]={c,c};cfg[1].r=2;cfg[1].q=c.q2;cfg[1].v=c.v2;cfg[1].a=c.a2;cfg[1].b=c.b2;
  for(int i=0;i<5;i++)cfg[1].cell[i]=c.cell2[i];
  int n=c.n,m=n/2+1,L=m*m*m,N=n*n*n,nb=(N+255)/256,blocks=(L+255)/256;
  Row *part,*out;Z *u[2],*p[2];double *bu,*bp,*bs,*S;
  for(double** v:{&bu,&bp,&bs,&S})OK(cudaMalloc(v,8ULL*L));
  OK(cudaMalloc(&part,sizeof(Row)*nb));OK(cudaMalloc(&out,sizeof(Row)*(c.steps+1)*2));
  for(int j=0;j<2;j++){
   OK(cudaMalloc(&u[j],48ULL*N));OK(cudaMalloc(&p[j],48ULL*N));
   pulse<<<nb,256>>>(cfg[j],u[j],p[j]);
  }
  double norm=0.;
  for(int x=-50;x<=50;x++)for(int y=-50;y<=50;y++)for(int z=-50;z<=50;z++){
   double q=.04*(x*x+y*y+z*z);if(q<=64*c.scale*c.scale)norm+=.008*exp(-q/(5.12*c.scale*c.scale));
  }
  start<<<blocks,256>>>(n,1,c.strength,norm,c.scale,bu,bp,bs);
  OK(cudaMemset(bu,0,8ULL*L));OK(cudaMemset(bp,0,8ULL*L));
  double B=A+.04*A*(-12*(1+K)-1+.2*log(A)),carrier[8]={A,B,-B,-A,-A,-B,B,A};
  for(int t=-c.ramp-c.hold;t<=c.steps;t++){
   double U=carrier[(t+c.ramp+c.hold)%8],f=-.8+.2*log(fabs(U));
   double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
   respond<<<blocks,256>>>(n,bu,bp,S,bs,level,f);
   if(t>=0){
    for(int r=0;r<2;r++){
     variation<<<nb,256>>>(cfg[r],bu,S,u[r],p[r],t,U,f,part);
     collapse<<<1,256>>>(part,out+2*t+r,nb);
     swap(u[r],p[r]);
    }
   }
   swap(bu,bp);
  }
  vector<Row> data(2*(1+c.steps));OK(cudaMemcpy(data.data(),out,sizeof(Row)*data.size(),cudaMemcpyDeviceToHost));
  for(int t=0;t<=c.steps;t++){
   cout<<id<<" "<<t;
   for(int r=0;r<2;r++)for(double v:data[2*t+r].f)cout<<" "<<v;
   cout<<"\n";
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cerr<<id<<" completed\n";cout.flush();
  for(int j=0;j<2;j++){OK(cudaFree(u[j]));OK(cudaFree(p[j]));}
  for(double*v:{bu,bp,bs,S})OK(cudaFree(v));OK(cudaFree(part));OK(cudaFree(out));
 }
}
