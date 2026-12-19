int main(){
 int T,cases;double amp,width,phase,b,ar,ai,br,bi,ac[5],bc[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&width,&phase,&b,&ar,&ai,&br,&bi)!=10)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(double&x:bc)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z/5);ss[z]=sin(2*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,bc,sizeof(bc)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 auto zs=[](){return (Z*)alloc(2*V);};
 Z*q=zs(),*prev=zs(),*r=zs(),*prior=zs(),*p=zs(),*old=zs(),*u=zs(),*last=zs(),*v=zs(),*before=zs();
 Z*sq=zs(),*sp=zs(),*sr=zs(),*sn=zs();
 double*m=alloc(V),*mp=alloc(V),*M3=alloc(V),*M3p=alloc(V),*b0=alloc(V),*b2=alloc(V),*s=alloc(V),*t=alloc(V);
 double*a1=alloc(V),*a2=alloc(V),*a3=alloc(V),*a4=alloc(V);
 double*partial=alloc(NC*NB),*output=alloc(42*NC);
 vector<double> host(42*NC);
 auto clearSource=[&](){
  for(auto f:{q,prev,r,prior})OK(cudaMemset(f,0,16ULL*V));
  for(auto f:{m,mp,M3,M3p})OK(cudaMemset(f,0,8ULL*V));
 };
 clearSource();
 init<<<NB,BS>>>(q,prev,0,width,amp,phase,ar,ai,true);
 auto step=[&](int tick,bool dual){
  double fp=-.8+.2*log(fabs(U[tick%8]));
  if(dual){
   evolve<true><<<NB,BS>>>(q,prev,r,prior,p,old,u,last,v,before,s,t,b0,b2,fp);
   swap(p,old);swap(u,last);swap(v,before);
  }else{
   evolve<false><<<NB,BS>>>(q,prev,r,prior,p,old,u,last,v,before,s,t,b0,b2,fp);
  }
  meanstep<<<NB,BS>>>(m,mp,b0,fp);
  meanstep<<<NB,BS>>>(M3,M3p,b2,fp);
  swap(q,prev);swap(r,prior);swap(m,mp);swap(M3,M3p);
 };
 for(int tick=0;tick<T;tick++){
  filter<<<NB,BS>>>(m,M3,s,t);
  step(tick,false);
 }
 auto copy=[&](bool save){
  auto z=[&](auto a,auto b){OK(cudaMemcpy(save?a:b,save?b:a,sizeof(*a)*V,cudaMemcpyDeviceToDevice));};
  z(sq,q);z(sp,prev);z(sr,r);z(sn,prior);z(a1,m);z(a2,mp);z(a3,M3);z(a4,M3p);
 };
 copy(true);
 for(int i=0;i<=cases;i++){
  int d=0;
  if(i){
   if(scanf("%d",&d)!=1)return 2;
   copy(false);
  }else clearSource();
  init<<<NB,BS>>>(p,old,d,5.,b,0.,br,bi,false);
  for(auto f:{u,last,v,before})OK(cudaMemset(f,0,16ULL*V));
  for(int index=0;index<42;index++){
   filter<<<NB,BS>>>(m,M3,s,t);
   measure<<<NB,BS>>>(p,old,u,last,v,before,s,t,partial,d);
   reduce<<<NC,BS>>>(partial,output+index*NC);
   if(index<41)step(T+index,true);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
 }
}
