from pathlib import Path
s=Path('../../round63/finite/test.cu').read_text()
def sub(old,new):
 global s
 assert s.count(old)==1
 s=s.replace(old,new)
sub('__global__ void slice(',r'''
__global__ void matched(Graph g,double*u,double*p,const double*A,const double*B,int a,int k,double W,int cut){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*g.m*g.h*g.n)return;
 int x=i/5%g.m,y=i/(5*g.m)%g.h,w=i/(5*g.m*g.h);
 if(cut){
  double X=.2*remainder(double(x),double(g.m)),Y=.2*remainder(double(y),double(g.h)),Z=.2*remainder(w-W,double(g.n));
  if(X*X+Y*Y+Z*Z>100+1e-9)return;
 }
 double angle=TAU*a*(x%5)/5+TAU*k*(y%25)/25;
 double q=.04*cos(angle);
 u[i]+=q*A[i];p[i]+=q*B[i];
}
__global__ void slice(''')
sub('int m=atoi(argv[1]),n=m*2,h=m,R=atoi(argv[2])','int rule=atoi(argv[1]),m=150,n=m*2,h=m,R=rule==3?4:10')
sub('double *u,*p,*U,*P,*oscbuf,*plane;','double *u,*p,*U,*P,*oscbuf,*plane,*A,*B;')
sub('for(double** f:{&u,&p,&U,&P})','for(double** f:{&u,&p,&U,&P,&A,&B})')
sub('  if(t==0||(pos','  if(t==2){CHECK(cudaMemcpy(A,u,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(B,p,N*8ULL,cudaMemcpyDeviceToDevice));}\n  if(t==0||(pos')
sub('    if((t==0&&b>=0)||(t==2&&a>=0))addpulse','    if(t==2&&a>=0&&rule)matched<<<(N+255)/256,256>>>(g,u,p,A,B,a,phase,cen[0].w,rule==2);\n    if((t==0&&b>=0)||(t==2&&a>=0&&!rule))addpulse')
Path('localized.cu').write_text(s)
