 Z*q=(Z*)alloc(2*V),*p=(Z*)alloc(2*V),*saveQ=(Z*)alloc(2*V),*saveP=(Z*)alloc(2*V);
 Z*z=(Z*)alloc(2*V),*old=(Z*)alloc(2*V),*u[channels],*v[channels];
 for(int c=0;c<channels;c++){u[c]=(Z*)alloc(2*V);v[c]=(Z*)alloc(2*V);}
 double*m=alloc(VW),*prior=alloc(VW),*saveM=alloc(VW),*saveN=alloc(VW),*out=alloc(VW),*extended=alloc(VW),*s=alloc(V);
 double*partial=alloc(NC*NB),*output=alloc(channels*42*NC);
 vector<double> host(channels*42*NC);
 init<<<NB,BS>>>(q,p,0,width,amp,phase,ar,ai,true);
 OK(cudaMemset(m,0,8ULL*VW));OK(cudaMemset(prior,0,8ULL*VW));OK(cudaMemset(out,0,8ULL*VW));
 auto step=[&](int t){
  double fp=-.8+.2*log(fabs(U[t%8]));
  emit<<<NB,BS>>>(q,p,out,fp);
  neutral<<<NBW,BS>>>(m,prior,out,t<T?nullptr:extended,fp);
  swap(q,p);swap(m,prior);
 };
 for(int t=0;t<T;t++)step(t);
 OK(cudaMemcpy(saveQ,q,16ULL*V,cudaMemcpyDeviceToDevice));
 OK(cudaMemcpy(saveP,p,16ULL*V,cudaMemcpyDeviceToDevice));
 OK(cudaMemcpy(saveM,m,8ULL*VW,cudaMemcpyDeviceToDevice));
 OK(cudaMemcpy(saveN,prior,8ULL*VW,cudaMemcpyDeviceToDevice));
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 2;
  if(i){
   OK(cudaMemcpy(q,saveQ,16ULL*V,cudaMemcpyDeviceToDevice));
   OK(cudaMemcpy(p,saveP,16ULL*V,cudaMemcpyDeviceToDevice));
   OK(cudaMemcpy(m,saveM,8ULL*VW,cudaMemcpyDeviceToDevice));
   OK(cudaMemcpy(prior,saveN,8ULL*VW,cudaMemcpyDeviceToDevice));
  }
  init<<<NB,BS>>>(z,old,d,5.,b,0.,br,bi,false);
  for(int c=0;c<channels;c++){OK(cudaMemset(u[c],0,16ULL*V));OK(cudaMemset(v[c],0,16ULL*V));}
  for(int t=0;t<42;t++){
   step(T+t);
   for(int c=0;c<channels;c++){
    selectImage<<<NB,BS>>>(extended,s,d,c);
    measure<<<NB,BS>>>(z,old,u[c],v[c],s,partial,d);
    reduce<<<NC,BS>>>(partial,output+(c*42+t)*NC);
    if(t==41)continue;
    receive<<<NB,BS>>>(z,old,u[c],v[c],s,-.8+.2*log(fabs(U[(t+T)%8])),c==channels-1);
    swap(u[c],v[c]);
   }
   if(t<41)swap(z,old);
  }
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d\n",d);
 }
}
