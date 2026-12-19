 Tags u,v;
 for(int j=0;j<4;j++){
  u.now[j]=zs();u.prev[j]=zs();v.now[j]=zs();v.prev[j]=zs();
 }
 if(nphase!=4||harm!=1)return 9;
 for(int i=0;i<cases;i++){
  int d;if(scanf("%d",&d)!=1)return 1;
  for(int j=0;j<4;j++)for(Z*z:{u.now[j],u.prev[j],v.now[j],v.prev[j]})OK(cudaMemset(z,0,16ULL*V));
  for(int j=0;j<nphase;j++){
   double x=j==0?1.:j==2?-1.:0.,z=j==1?1.:j==3?-1.:0.;
   inject<<<NB,BS>>>(sq,sp,q,p,d,1,b,br,bi,5.,false,x,z);
   collect<<<NB,BS>>>(q,p,u,j);
   for(int t=T;t<T+40;t++)advance(t);
   collect<<<NB,BS>>>(q,p,v,j);
  }
  measure<<<NB,BS>>>(u,v,partial);
  reduce<<<NC,BS>>>(partial,output);
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d nphase %d harm %d gamma %.12g\n",d,nphase,harm,gamma);
 }
}
