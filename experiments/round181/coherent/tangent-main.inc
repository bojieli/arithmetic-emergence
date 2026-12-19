Z* zs(){return (Z*)alloc(2*V);}
int main(){
 int T,cases;double amp,phase,b,ar,ai,br,bi,ac[5],cc[5],ss[5];
 if(scanf("%d%d%lf%lf%lf%lf%lf%lf%lf",&T,&cases,&amp,&phase,&b,&ar,&ai,&br,&bi)!=9)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 for(int z=0;z<5;z++){cc[z]=cos(2*M_PI*z/5);ss[z]=sin(2*M_PI*z/5);}
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));OK(cudaMemcpyToSymbol(probe,ac,sizeof(ac)));
 OK(cudaMemcpyToSymbol(co,cc,sizeof(cc)));OK(cudaMemcpyToSymbol(si,ss,sizeof(ss)));
 Z*q=zs(),*past=zs(),*p=zs(),*prev=zs(),*r=zs(),*old=zs(),*u=zs(),*prior=zs(),*v=zs(),*before=zs();
 Z*mc=zs(),*last=zs(),*bc=zs(),*sc=zs(),*sq=zs(),*sp=zs();
 double*m=alloc(V),*mp=alloc(V),*out=alloc(V),*s=alloc(V),*sm=alloc(V),*sn=alloc(V);
 double*partial=alloc(NC*NB),*output=alloc(NC);
 vector<double> host(NC);
 init<<<NB,BS>>>(q,past,0,12.,amp,phase,ar,ai,true);
 OK(cudaMemset(m,0,8ULL*V));OK(cudaMemset(mp,0,8ULL*V));
 for(int t=0;t<T;t++){
  double fp=-.8+.2*log(fabs(U[t%8]));
  emit<<<NB,BS>>>(q,past,out,fp);
  neutral<<<NB,BS>>>(m,mp,out,nullptr,fp);
  swap(q,past);swap(m,mp);
 }
 OK(cudaMemcpy(sq,q,16ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(sp,past,16ULL*V,cudaMemcpyDeviceToDevice));
 OK(cudaMemcpy(sm,m,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(sn,mp,8ULL*V,cudaMemcpyDeviceToDevice));
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 2;
  if(i){
   OK(cudaMemcpy(q,sq,16ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(past,sp,16ULL*V,cudaMemcpyDeviceToDevice));
   OK(cudaMemcpy(m,sm,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(mp,sn,8ULL*V,cudaMemcpyDeviceToDevice));
  }
  init<<<NB,BS>>>(p,prev,d,5.,b,0.,br,bi,false);
  for(Z*field:{r,old,u,prior,v,before,mc,last})OK(cudaMemset(field,0,16ULL*V));
  for(int t=T;t<T+40;t++){
   double fp=-.8+.2*log(fabs(U[t%8]));
   emit<<<NB,BS>>>(q,past,out,fp);
   neutral<<<NB,BS>>>(m,mp,out,s,fp);
   interference<<<NB,BS>>>(q,p,bc);
   crossmean<<<NB,BS>>>(mc,last,bc,sc,fp);
   receive<<<NB,BS>>>(q,p,prev,r,old,u,prior,v,before,s,sc,fp);
   swap(q,past);swap(m,mp);swap(mc,last);swap(p,prev);swap(r,old);swap(u,prior);swap(v,before);
  }
  measure<<<NB,BS>>>(p,prev,r,old,u,prior,v,partial,d);
  reduce<<<NC,BS>>>(partial,output);
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
 }
}
