int main(){
 int T,cases;double amp,width,phase,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&width,&phase,&b,&ar,&ai,&br,&bi)!=10)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z/5);ss[z]=sin(2*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 constexpr size_t A0=medium::V;
 constexpr int blocks=medium::NB,length=40*REF+2;
 Z*q=(Z*)alloc(2*A0),*p=(Z*)alloc(2*A0),*z=(Z*)alloc(2ULL*V),*past=(Z*)alloc(2ULL*V),*u=(Z*)alloc(2ULL*V),*v=(Z*)alloc(2ULL*V);
 double*m=alloc(A0),*prior=alloc(A0),*out=alloc(A0),*s=alloc(V);
 double*partial=alloc(NC*NB),*output=alloc(length*NC);
 vector<double> host(length*NC);
 medium::init<<<blocks,BS>>>(q,p,0,width,amp,phase,ar,ai,true);
 OK(cudaMemset(m,0,8*A0));OK(cudaMemset(prior,0,8*A0));
 auto step=[&](int t){
  double fp=-.8+.2*log(fabs(U[t%8]));
  medium::emit<<<blocks,BS>>>(q,p,out,fp);
  medium::neutral<<<blocks,BS>>>(m,prior,out,nullptr,fp);
  swap(q,p);swap(m,prior);
 };
 for(int t=0;t<T;t++)step(t);
 double*save=(double*)malloc(48*A0);
 if(!save)return 8;
 auto checkpoint=[&](bool restore){
  size_t offset=0;
  auto copy=[&](auto ptr){
   if(restore)OK(cudaMemcpy(ptr,save+offset,A0*sizeof(*ptr),cudaMemcpyHostToDevice));
   else OK(cudaMemcpy(save+offset,ptr,A0*sizeof(*ptr),cudaMemcpyDeviceToHost));
   offset+=A0*sizeof(*ptr)/8;
  };
  copy(q);copy(p);copy(m);copy(prior);
 };
 checkpoint(false);fprintf(stderr,"ready at t %d\n",T);
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 2;
  if(i)checkpoint(true);
  init<<<NB,BS>>>(z,past,0,5.*REF,b,0.,br,bi,false);
  OK(cudaMemset(u,0,16ULL*V));OK(cudaMemset(v,0,16ULL*V));
  for(int t=0;t<length;t++){
   project<<<NB,BS>>>(m,s,d);
   measure<<<NB,BS>>>(z,past,u,v,s,partial,0);
   reduce<<<NC,BS>>>(partial,output+t*NC);
   if(t==length-1)break;
   receive<<<NB,BS>>>(z,past,u,v,s,-.8+.2*log(fabs(U[(t+T)%8])));
   swap(z,past);swap(u,v);
   step(t+T);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"station %d\n",d);
 }
 free(save);
}
