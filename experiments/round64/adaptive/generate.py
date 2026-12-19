from pathlib import Path
s=Path('../../round63/projection/reset.cu').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('struct Work{double e[6];};','struct Work{double e[8];};')
i=s.index('__global__ void intervene(');j=s.index('  double a=0,b=0;for',i)
s=s[:i]+r'''__global__ void weights_local(Graph g,double*u,double*p,double*mask,int radius,int shift){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n)return;
 if(!radius){mask[i]=0;return;}
 int k=(i+shift*g.m*g.h)%(g.m*g.h*g.n);
 double e=0;
 for(int l=0;l<5;l++)e+=.2*energy(g,5*k+l,u,p);
 double r=sqrt(fmax(0.,-10.1*log(fmax(e,1e-100)/.55)));
 mask[i]=r<=radius-1?1:r>=radius+1?0:.5+.5*cos(TAU*(r-radius+1)/4);
}
__global__ void intervene(Graph g,double*u,double*p,double*U,double*P,const double*mask,Work*cost){
 int i=blockIdx.x*256+threadIdx.x;
 double h=0,d=0;
 if(i<g.m*g.h*g.n*5){
  h=mask[i/5];
'''+s[j:]
i=s.index('__global__ void audit(');j=s.index(' double x=0,y=0;',i)
s=s[:i]+r'''__global__ void outside(Graph g,double*u,double*p,double*U,double*P,const double*mask,Center c,int radius,Work*cost){
 int i=blockIdx.x*256+threadIdx.x;
 double h=0,d=0;
 if(i<g.m*g.h*g.n && mask[i]>0){
  double X=remainder(double(i%g.m)-c.x,double(g.m)),Y=remainder(double(i/g.m%g.h),double(g.h)),W=remainder(i/g.m/g.h-c.w,double(g.n));
  if(.2*sqrt(X*X+Y*Y+W*W)>radius+1){
   h=mask[i];for(int j=5*i;j<5*i+5;j++)d+=(U[j]-u[j])*(U[j]-u[j])+(P[j]-p[j])*(P[j]-p[j]);
  }
 }
 double a=sum256(h),b=sum256(d);
 if(!threadIdx.x){atomicAdd(&cost->e[6],a);atomicAdd(&cost->e[7],b);}
}
__global__ void audit(Graph g,const double*u,const double*U,const double*mask,unsigned long long*errs){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n||mask[i]==0)return;
 double retain=1-mask[i];
'''+s[j:]
sub('double dt=.2,v=.35,c2=1.01','double dt=.2,v=atoi(argv[2])==27?.27:.35,c2=1.01')
sub('double *u,*p,*U,*P,','double *maskLocal;CHECK(cudaMalloc(&maskLocal,8ULL*L));double *u,*p,*U,*P,')
sub('     intervene<<<(N+255)/256,256>>>(g,u,p,temp1,temp2,cen[1],rad,shift,devCost+phase);','''     weights_local<<<nb,256>>>(g,u,p,maskLocal,rad,shift);
     intervene<<<(N+255)/256,256>>>(g,u,p,temp1,temp2,maskLocal,devCost+phase);
     outside<<<nb,256>>>(g,u,p,temp1,temp2,maskLocal,cen[1],rad,devCost+phase);''')
for old,new in [('temp1','u'),('temp2','p')]:
 sub(f'audit<<<nb,256>>>(g,{new},{old},cen[1],rad,shift,errs);',f'audit<<<nb,256>>>(g,{new},{old},maskLocal,errs);')
Path('adaptive.cu').write_text(s)
