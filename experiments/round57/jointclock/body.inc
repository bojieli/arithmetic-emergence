 Sample*data;
 CHECK(cudaMalloc(&data,4*frames*sizeof(Sample)));CHECK(cudaMemset(data,0,4*frames*sizeof(Sample)));
 auto measure=[&](int t,int label,const double*u,const double*p){
   int j=(t+300)/2;
   Sample* rec=data+frames*label+j;
   if(!label||t%10==0){
    moments<<<nb,256>>>(graph,u,p,weights,part,0);
    if(!label)reduce_center<<<1,256>>>(graph,part,nb,centers+j);
    energy<<<1,256>>>(graph,part,nb,rec);
   }
   project<<<1,1>>>(graph,u,p,centers+j,rec);
   readtag<<<1,1>>>(graph,u,centers+j,&rec->tag);
 };
 for(int t=-300;t<=T;t++){
   if(t==0){
      CHECK(cudaMemcpy(U,ua[0],8ULL*N,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(P,pa[0],8ULL*N,cudaMemcpyDeviceToDevice));
      extract<<<nb,256>>>(graph,ua[1],mode);extract<<<nb,256>>>(graph,pa[1],before);
   }
   if(t%2==0)for(int i=0;i<2;i++)measure(t,i,ua[i],pa[i]);
   if(t<T)for(int j=0;j<2;j++){
     update<<<(N+255)/256,256>>>(graph,ua[j],pa[j],N);std::swap(ua[j],pa[j]);
   }
 }
 CHECK(cudaDeviceSynchronize());fprintf(stderr,"baseline %d done\n",axis);
 apply<<<nb,256>>>(graph,U,mode,ua[0],ua[1],centers+150,4,0,0,0);
 apply<<<nb,256>>>(graph,P,before,pa[0],pa[1],centers+150,4,0,0,0);
 for(int t=0;t<=T;t++){
  if(t%2==0)for(int i=0;i<2;i++)measure(t,i+2,ua[i],pa[i]);
  if(t<T)for(int j=0;j<2;j++){
     update<<<(N+255)/256,256>>>(graph,ua[j],pa[j],N);std::swap(ua[j],pa[j]);
  }
 }
 CHECK(cudaGetLastError());CHECK(cudaDeviceSynchronize());
 std::vector<Sample> records(4*frames);
 CHECK(cudaMemcpy(records.data(),data,records.size()*sizeof(Sample),cudaMemcpyDeviceToHost));
 for(int l=0;l<4;l++)for(int j=l<2?0:150;j<frames;j++){
  Sample r=records[l*frames+j];
  printf("%d %.6g %d %.1f %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",axis,v,l,.4*j-60,.2*r.x,.2*r.w,r.energy,r.z,r.re,r.im,r.tag.x,r.tag.y);
 }
}
