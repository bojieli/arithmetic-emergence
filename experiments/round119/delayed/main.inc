int main(){
 int T,cases;double amp,gamma,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&gamma,&b,&ar,&ai,&br,&bi)!=9)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(4*M_PI*z/5);ss[z]=sin(4*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 int guard=0;OK(cudaMemcpyToSymbol(bad,&guard,4));
 double *q=alloc(5ULL*V),*p=alloc(5ULL*V),*lap=alloc(5ULL*V),*prod=alloc(5ULL*V);
 double *S=alloc(V),*src=alloc(V),*sq=alloc(5ULL*V),*sp=alloc(5ULL*V);
 double *partial=alloc(NC*MB),*output=alloc(41*NC);
 vector<double> host(41*NC);
 init<<<NB,BS>>>(q,p,-1,amp,7.5,ar,ai,true);
 auto advance=[&](int t){
  prep<2><<<NB,BS>>>(q,lap,S,prod,src);
  nonlinear<<<NB,BS>>>(q,p,lap,S,prod,src,U[t%8],-.8+.2*log(fabs(U[t%8])),gamma);
  swap(q,p);
  if((t+1)%8==0){
   OK(cudaMemcpyFromSymbol(&guard,bad,4));
   if(guard){fprintf(stderr,"excursion by step %d\n",t+1);exit(7);}
  }
 };
 for(int t=0;t<T;t++){advance(t);if(t%80==0)fprintf(stderr,"prep %d\n",t);}
 swap(q,sq);swap(p,sp);
 for(int i=0;i<cases;i++){
  int center,mode,sign;
  if(scanf("%d%d%d",&center,&mode,&sign)!=3)return 1;
  inject<<<NB,BS>>>(sq,sp,q,p,center,mode,sign*b,br,bi);
  for(int k=0;k<=40;k++){
   measure<<<MB,BS>>>(q,partial,center);
   reduce<<<NC,BS>>>(partial,output+k*NC);
   if(k<40)advance(T+k);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d %d %d\n",center,mode,sign);
 }
}
