from pathlib import Path
s=Path('../../round61/twopass/twopass.cu').read_text()
def sub(a,b,n=1):
 global s
 assert s.count(a)==n,a
 s=s.replace(a,b)
sub('int main(int argc,char**argv){',r'''
struct Work{double e[6];};
__device__ double energy(Graph g,int i,double*u,double*p){
 double E,rhs=g.rhs(i,u,E);
 double v=(u[i]-p[i])/g.dt+.5*g.dt*rhs;
 return .5*(E+v*v);
}
__global__ void intervene(Graph g,double*u,double*p,const double*A,const double*B,double*U,double*P,Center c,int radius,int shift,int blank,Work*cost){
 int i=blockIdx.x*256+threadIdx.x;
 double h=0,d=0;
 if(i<g.m*g.h*g.n*5){
  double dx=.2*remainder(i/5%g.m-c.x,double(g.m)),dy=.2*remainder(double(i/5/g.m%g.h),double(g.h)),dw=.2*remainder(i/5/g.m/g.h-c.w+shift,double(g.n));
  double r=sqrt(dx*dx+dy*dy+dw*dw);
  h=radius==0?0:r<=radius-1?1:r>=radius+1?0:.5+.5*cos(TAU*(r-radius+1)/4);
  double a=(blank?0:A[i]),b=(blank?0:B[i]);
  U[i]=h==1?a:u[i]+h*(a-u[i]);P[i]=h==1?b:p[i]+h*(b-p[i]);
  d=(U[i]-u[i])*(U[i]-u[i])+(P[i]-p[i])*(P[i]-p[i]);
 }
 double w=sum256(h*.2),v=sum256(d);
 if(!threadIdx.x){atomicAdd(&cost->e[4],w);atomicAdd(&cost->e[5],v);}
}
__global__ void account(Graph g,double*u,double*p,double*U,double*P,Work*cost){
 int i=blockIdx.x*256+threadIdx.x;
 double x=0,y=0;
 if(i<g.m*g.h*g.n*5){x=energy(g,i,u,p);y=energy(g,i,U,P);}
 double a=sum256(x),b=sum256(y),d=sum256(y-x),s=sum256(fabs(y-x));
 if(!threadIdx.x){atomicAdd(&cost->e[0],a);atomicAdd(&cost->e[1],b);atomicAdd(&cost->e[2],d);atomicAdd(&cost->e[3],s);}
}
int main(int argc,char**argv){''')
sub('int times[]={212,394,424,454};','int times[]={212,394,424,454,514};')
sub('double *u,*p,*U,*P,*oscbuf,*plane;','double *u,*p,*U,*P,*oscbuf,*plane,*A,*B,*temp1,*temp2; Work *devCost; Work cost[5];CHECK(cudaMalloc(&devCost,sizeof(cost)));')
sub('for(double** f:{&u,&p,&U,&P})','for(double** f:{&u,&p,&U,&P,&A,&B,&temp1,&temp2})')
sub('if(t==0||(pos>0&&pos<=4','if(t==212){CHECK(cudaMemcpy(A,u,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(B,p,N*8ULL,cudaMemcpyDeviceToDevice));}\n  if(t==0||(pos>0&&pos<=5')
sub('t<=454','t<=514',2)
sub('t<454','t<514')
sub('4ULL*size2','5ULL*size2')
sub('host(4*size2)','host(5*size2)')
sub('4ULL*L*sizeof(double4)','5ULL*L*sizeof(double4)')
sub('&gpu,4*sizeof(Totals)','&gpu,5*sizeof(Totals)')
sub('for(int mode=0;mode<7;mode++){','for(int mode=0;mode<15;mode++){')
start=s.index('  if(quick&&');end=s.index('  for(int phase=',start)
s=s[:start]+'''  if(quick&&mode!=0&&mode!=5)continue;
  bool old=mode!=5&&mode!=11,newwrite=mode<12;
  int b2=mode<6?4:2,a2=a;
  int mask=mode>=12?mode-12:mode%6;
  int rad=mask==1||mask==3?5:mask==2||mask==4?10:0;
  int shift=mask==3||mask==4?125:0;
  CHECK(cudaMemset(devCost,0,sizeof(cost)));
'''+s[end:]
sub('    if(newwrite&&','''    if(t==212){
     intervene<<<(N+255)/256,256>>>(g,u,p,A,B,temp1,temp2,cen[1],rad,shift,blank,devCost+phase);
     account<<<(N+255)/256,256>>>(g,u,p,temp1,temp2,devCost+phase);
     swap(u,temp1);swap(p,temp2);
    }
    if(newwrite&&''')
sub('mode==6&&t==214?-.01:.01','.01')
sub('for(int k=0;k<4;k++)','for(int k=0;k<5;k++)',3)
sub('host.data(),dev,4*size2','host.data(),dev,5*size2')
sub('Totals sums[4];','CHECK(cudaMemcpy(cost,devCost,sizeof(cost),cudaMemcpyDeviceToHost));Totals sums[5];')
sub('   puts("");if(fwrite','   for(auto r:cost)for(double z:r.e)printf(" %.17g",z);\n   puts("");if(fwrite')
Path('reset.cu').write_text(s)
