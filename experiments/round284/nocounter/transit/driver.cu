 double*sa,*sp;
 OK(cudaMalloc(&sa,8ULL*V));OK(cudaMalloc(&sp,8ULL*V));
 for(int k=0;k<cases;k++){
  int phase;if(scanf("%d",&phase)!=1)return 1;
  if(phase>=0){
   source<<<NB,BS>>>(a,p,phase,re,im);
   for(int t=0;t<prep;t++){step(t);}
   OK(cudaMemcpy(sa,a,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(sp,p,8ULL*V,cudaMemcpyDeviceToDevice));
  }
  for(int sign=1;sign>=-1;sign-=2){
   if(sign<0&&phase>=0){
    OK(cudaMemcpy(a,sa,8ULL*V,cudaMemcpyDeviceToDevice));OK(cudaMemcpy(p,sp,8ULL*V,cudaMemcpyDeviceToDevice));
   }
   inject<<<NB,BS>>>(a,p,phase,sign);
   for(int t=0;t<=readlen;t++){
    readout<<<nrec,BS>>>(a,out+t*nrec);
    if(t<readlen)step(prep+t);
   }
   OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;
   OK(cudaMemcpy(records.data(),out,records.size()*8,cudaMemcpyDeviceToHost));
   if(fwrite(records.data(),8,records.size(),stdout)!=records.size())return 2;fflush(stdout);
   fprintf(stderr,"trial %d %d\n",phase,sign);
  }
 }
}
