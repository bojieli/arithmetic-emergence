Z* zs(){return (Z*)alloc(2*V);}
int main(){
 int T,cases,nphase,harm;double amp,gamma,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%d%d%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&nphase,&harm,&amp,&gamma,&b,&ar,&ai,&br,&bi)!=11)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*harm*z/5);ss[z]=sin(2*M_PI*harm*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 int guard=0;OK(cudaMemcpyToSymbol(bad,&guard,4));
 double *q=alloc(5ULL*V),*p=alloc(5ULL*V),*lap=alloc(5ULL*V),*prod=alloc(5ULL*V);
 double *S=alloc(V),*src=alloc(V),*sq=alloc(5ULL*V),*sp=alloc(5ULL*V);
 double *partial=alloc(NC*NB),*output=alloc(NC),*delta=alloc(V);
 vector<double> host(NC);
 init<<<NB,BS>>>(q,p,1,amp,12.,ar,ai,true);
 auto advance=[&](int t){
  edgeFirst<<<NB,BS>>>(q,lap,S,delta);
  edgeSecond<<<NB,BS>>>(gamma,q,S,delta,prod,src);
  nonlinear<<<NB,BS>>>(q,p,lap,S,prod,src,U[t%8],-.8+.2*log(fabs(U[t%8])),gamma);
  swap(q,p);
  if((t+1)%8==0){
   OK(cudaMemcpyFromSymbol(&guard,bad,4));
   if(guard){fprintf(stderr,"excursion by step %d\n",t+1);exit(7);}
  }
 };
 for(int t=0;t<T;t++)advance(t);
 swap(q,sq);swap(p,sp);
 Z*a=zs(),*y=zs(),*c=zs(),*f=zs(),*g=zs(),*h=zs();
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 1;
  for(Z*v:{a,y,c,f,g,h})OK(cudaMemset(v,0,16ULL*V));
  for(int active=0;active<2;active++)for(int j=0;j<nphase;j++){
   double phase=2*M_PI*j/nphase,x=cos(phase),z=sin(phase);
   inject<<<NB,BS>>>(sq,sp,q,p,d,active,b,br,bi,5.,false,x,z);
   for(int t=T;t<T+40;t++)advance(t);
   tag<<<NB,BS>>>(q,p,active?a:f,active?y:g,active?c:h,2*x/nphase,2*z/nphase);
  }
  measure<<<NB,BS>>>(a,y,c,f,g,h,partial,d);
  reduce<<<NC,BS>>>(partial,output);
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d nphase %d harm %d gamma %.12g\n",d,nphase,harm,gamma);
 }
}
