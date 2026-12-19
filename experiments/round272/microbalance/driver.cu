 size_t avail,total;OK(cudaMemGetInfo(&avail,&total));
 const size_t size=size_t(readlen)*blocks*nrec;
 size_t need=96ULL*V+8ULL*(NS+3*NF+planes+size);
 fprintf(stderr,"memory %zu free %zu needed\n",avail,need);
 if(need>.95*avail||need+7000000000ULL>avail)return 9;
 OK(cudaMemcpyToSymbol(co,cs,40));OK(cudaMemcpyToSymbol(sn,si,40));OK(cudaMemcpyToSymbol(wave,cell,40));
 int bad=0;OK(cudaMemcpyToSymbol(fault,&bad,4));
 double*a[2],*p[2],*S,*src,*direct,*stab,*old,*out;double2*u[2],*v[2];
 for(int j=0;j<2;j++){
  OK(cudaMalloc(&a[j],8ULL*V));OK(cudaMalloc(&p[j],8ULL*V));
  OK(cudaMalloc(&u[j],16ULL*V));OK(cudaMalloc(&v[j],16ULL*V));
 }
 OK(cudaMalloc(&S,8ULL*NS));OK(cudaMalloc(&src,8ULL*NF));OK(cudaMalloc(&direct,8ULL*NF));OK(cudaMalloc(&stab,8ULL*NF));OK(cudaMalloc(&old,8ULL*planes));
 OK(cudaMalloc(&out,8ULL*size));
 vector<double> records(size);
 auto step=[&](int t,bool active){
  double f=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  double*row=out+size_t(active?t-prep:0)*nrec*blocks;
  if(active)cache<<<(planes+BS-1)/BS,BS>>>(p[0],p[1],old);
  for(int start=0;start<n;start+=L){
   bool test=active&&(start<=100*d||start+L>n-40*d);
   for(int j=0;j<(active?2:1);j++){
    filtered<<<(NS+BS-1)/BS,BS>>>(a[j],S,start);
    matter<<<(NF+BS-1)/BS,BS>>>(S,u[j],v[j],src,direct,stab,f,start);
    neutral<<<(N+BS-1)/BS,BS>>>(a[j],p[j],src,f,start);
    if(test)force<<<blocks,BS>>>(a[0],a[1],src,direct,stab,row,start,j?-1:1);
   }
   if(test)moment<<<blocks,BS>>>(a[0],a[1],p[0],p[1],row,start);
  }
  if(active)probe<<<blocks,BS>>>(a[0],a[1],p[0],p[1],old,row,t-prep);
  for(int j=0;j<(active?2:1);j++){swap(a[j],p[j]);swap(u[j],v[j]);}
  if(t%32==31){OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return false;}
  return true;
 };
 for(int k=0;k<cases;k++){
  int mode;if(scanf("%d",&mode)!=1)return 1;
  OK(cudaMemset(out,0,8ULL*size));
  if(mode==1){
   source<<<NB,BS>>>(a[0],p[0],u[0],v[0],re,im);
   for(int t=0;t<prep;t++){if(!step(t,false))return 7;if(t%80==0)fprintf(stderr,"prep %d\n",t);}
   auto copy=[&](void*x,void*y,size_t len){OK(cudaMemcpy(y,x,len*V,cudaMemcpyDeviceToDevice));};
   copy(a[0],a[1],8);copy(p[0],p[1],8);copy(u[0],u[1],16);copy(v[0],v[1],16);
  }
  for(int j=0;j<2;j++)inject<<<NB,BS>>>(a[j],p[j],u[j],v[j],mode,j?-1:1,16);
  for(int t=0;t<readlen;t++){
   if(!step(t+prep,true))return 7;
   if(t%80==0)fprintf(stderr,"evolve %d %d\n",mode,t);
  }
  OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;
  OK(cudaMemcpy(records.data(),out,size*8,cudaMemcpyDeviceToHost));
  for(int j=0;j<readlen*nrec;j++){
   double z=0;for(int i=0;i<blocks;i++)z+=records[blocks*j+i];
   if(fwrite(&z,8,1,stdout)!=1)return 2;
  }
  fflush(stdout);fprintf(stderr,"trial %d\n",mode);
 }
}
