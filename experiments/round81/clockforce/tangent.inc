__device__ double2 rot(double2 x,double c,double s){return make_double2(c*x.x-s*x.y,s*x.x+c*x.y);}
__global__ void pulse(Config c,double2*u,double2*p){
 int i=blockIdx.x*256+threadIdx.x,m=c.m;
 if(i>=m*m*m)return;
 int x=i%m,y=i/m%m,w=i/(m*m),W=w>m/2?w-m:w;
 double X=.2*min(x,m-x),Y=.2*min(y,m-y),z=.2*W;
 double g=c.eps*c.cell[x%5],s=2*c.width*c.width;
 double a=g*exp(-(X*X+Y*Y+z*z)/s),d=z+.2*c.v;
 double b=g*exp(-(X*X+Y*Y+d*d)/s);
 double phi=c.q*W;
 u[i]=make_double2(a*cos(phi),a*sin(phi));p[i]=rot(make_double2(b*cos(phi),b*sin(phi)),c.a,c.b);
}
__global__ void tangent(Config c,const double*base,const double2*u,double2*p){
 int i=blockIdx.x*256+threadIdx.x,m=c.m,d=m*m,l=d*m;
 if(i>=l)return;
 int x=i%m,y=i/m%m,w=i/d;
 int offsets[12]={x==m-1?1-m:1,x?-1:m-1,y==m-1?m-d:m,y?-m:d-m,w==m-1?d-l:d,w?-d:l-d,
   x>=m-5?5-m:5,x<5?m-5:-5,y>=m-5?5*m-d:5*m,y<5?d-5*m:-5*m,w>=m-5?5*d-l:5*d,w<5?l-5*d:-5*d};
 double z=base[idx(x-c.bx,y,w-c.bw,m)];
 double g=-.8+.2*log(fabs(z));
 double2 q=u[i];double a=g*q.x,b=g*q.y;
 double phase=2*pi*c.r*(x%5)/5,co=cos(phase),si=sin(phase);
 #pragma unroll
 for(int k=0;k<12;k++){
  auto h=u[i+offsets[k]];
  if(k==2)h=rot(h,co,si);
  if(k==3)h=rot(h,co,-si);
  double weight=k<6?K:1.;
  a+=weight*(h.x-q.x);b+=weight*(h.y-q.y);
 }
 p[i]=make_double2(2*q.x-p[i].x+.04*a,2*q.y-p[i].y+.04*b);
}
__global__ void measure(Config c,int t,const double2*u,const double2*p,Row*part){
 int i=blockIdx.x*256+threadIdx.x,m=c.m;
 Row q={};
 if(i<m*m*m){
  int x=i%m,y=i/m%m,w=i/(m*m);
  double J=(u[i].x*p[i].y-u[i].y*p[i].x)/dt;
  double X=2*pi*x/m,Y=2*pi*y/m,W=2*pi*w/m;
  q.f[0]=J;q.f[1]=J*cos(X);q.f[2]=J*sin(X);q.f[3]=J*cos(Y);q.f[4]=J*sin(Y);
  q.f[5]=J*cos(W);q.f[6]=J*sin(W);
  int a=min(x,m-x),b=min(y,m-y);
  double d=remainder(w-c.v*t,double(m));
  double g=exp(-.04*(a*a+b*b+d*d)/(2*c.width*c.width))*c.cell[x%5];
  auto h=rot(u[i],cos(c.q*d),-sin(c.q*d));
  q.f[7]=g*h.x;q.f[8]=g*h.y;q.f[9]=g*g;
 }
 for(int j=0;j<10;j++){
  double a=reduce(q.f[j]);if(!threadIdx.x)part[blockIdx.x].f[j]=a;
 }
}
__global__ void local(Config c,double2*u,double2*out){
 int w=blockIdx.x*256+threadIdx.x;if(w>=c.n)return;
 double a=0,b=0,norm=0;
 for(int j=-2;j<=2;j++){
  int x=(j+c.m)%c.m;
  auto z=u[w*c.n*c.n+x];double h=c.cell[x%5];
  a+=h*z.x;b+=h*z.y;norm+=h*h;
 }
 out[w]=make_double2(a/norm,b/norm);
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id;
 while(cin>>id>>c.m>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b>>c.ramp>>c.hold>>c.bg>>c.j>>c.bx>>c.bw){
  c.n=c.m;
  for(double &x:c.cell)cin>>x;
  int n=c.n,m=n/2+1,L=m*m*m,N=n*n*n,nb=(N+255)/256;
  Row *part,*out;double *bu,*bp,*bs;double2 *u,*p,*track,*sig;
  for(double2** t:{&u,&p})OK(cudaMalloc(t,16ULL*N));
  for(double** t:{&bu,&bp,&bs})OK(cudaMalloc(t,8ULL*L));
  OK(cudaMalloc(&part,sizeof(Row)*nb));OK(cudaMalloc(&out,sizeof(Row)));
  OK(cudaMalloc(&track,sizeof(double2)*n*(1+c.steps/8)));OK(cudaMalloc(&sig,sizeof(double2)*n));
  double norm=0.;
  for(int x=-40;x<=40;x++)for(int y=-40;y<=40;y++)for(int z=-40;z<=40;z++){
   double q=.04*(x*x+y*y+z*z);if(q<=64)norm+=.008*exp(-q/5.12);
  }
  start<<<(L+255)/256,256>>>(n,c.bg,c.j,norm,bu,bp,bs);
  pulse<<<nb,256>>>(c,u,p);
  vector<double2> z(n);
  for(int t=-c.ramp-c.hold;t<=c.steps;t++){
   double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
   if(t>=0){
    if(t%8==0){
     measure<<<nb,256>>>(c,t,u,p,part);collapse<<<1,256>>>(part,out,nb);
     local<<<(n+255)/256,256>>>(c,u,sig);
     Row s;OK(cudaMemcpy(&s,out,sizeof(Row),cudaMemcpyDeviceToHost));OK(cudaMemcpy(z.data(),sig,n*sizeof(double2),cudaMemcpyDeviceToHost));
     int w0=round(t*c.v);
     cout<<id<<" "<<t<<" "<<w0<<" "<<s.f[7]/s.f[9]<<" "<<s.f[8]/s.f[9]<<" 0 0 "<<s.f[0]*.008;
     for(int j=1;j<=5;j+=2)cout<<" "<<.2*n*atan2(s.f[j+1],s.f[j])/(2*pi);
     for(int j=-12;j<=12;j++){auto h=z[(w0+j+n)%n];cout<<" "<<h.x<<" "<<h.y<<" 0 0";}
     cout<<"\n";
    }
    tangent<<<nb,256>>>(c,bu,u,p);swap(u,p);
   }
   relax<<<(L+255)/256,256>>>(n,bu,bp,bs,level);swap(bu,bp);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cerr<<id<<" completed\n";cout.flush();
  for(double*t:{bu,bp,bs})OK(cudaFree(t));
  for(double2*t:{u,p,track,sig})OK(cudaFree(t));
  OK(cudaFree(part));OK(cudaFree(out));
 }
}
