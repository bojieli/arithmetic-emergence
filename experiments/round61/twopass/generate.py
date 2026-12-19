from pathlib import Path
s=Path('../../round60/orientation/disk.cu').read_text()
s=s[:s.index(' double2 *dev;')]
def change(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
change('int axis=atoi(argv[1]),m=atoi(argv[2])','int quick=atoi(argv[1]),axis=0,m=150')
change('int times[]={182,197,212,227,242,257,272,287,302};','int times[]={212,394,424,454};')
change('t<=302;t++','t<=454;t++')
change('pos<=9','pos<=4')
change('int phase,int tick,int R)','int phase,int tick,int R,double amplitude)')
change('q[idx]+=.01*exp','q[idx]+=amplitude*exp')
s+=r'''
 double2 *dev;CHECK(cudaMalloc(&dev,4ULL*size2*sizeof(double2)));vector<double2> host(4*size2);
 double4 *records,*zero;Totals *gpu;
 CHECK(cudaMalloc(&records,4ULL*L*sizeof(double4)));CHECK(cudaMalloc(&zero,L*sizeof(double4)));
 CHECK(cudaMemset(zero,0,L*sizeof(double4)));CHECK(cudaMalloc(&gpu,4*sizeof(Totals)));
 for(int blank=0;blank<2;blank++)for(int a=1;a<5;a++)for(int mode=0;mode<7;mode++){
  if(quick&&(a!=1||mode>1))continue;
  bool old=mode!=1&&mode!=5,newwrite=mode!=2;
  int b2=mode==3||mode==4||mode==5?1:4,a2=mode==4||mode==5?5-a:a;
  for(int phase=0;phase<5;phase++){
   if(blank){CHECK(cudaMemset(u,0,N*8ULL));CHECK(cudaMemset(p,0,N*8ULL));}
   else{CHECK(cudaMemcpy(u,U,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(p,P,N*8ULL,cudaMemcpyDeviceToDevice));}
   pos=0;
   for(int t=0;t<=454;t++){
    if(t==times[pos]){gather<<<nb,256>>>(g,u,records+pos*L,phase);pos++;}
    if(old&&(t==0||t==2))addpulse<<<(N+255)/256,256>>>(g,u,cen[0],a,1,phase,t,R,.01);
    if(newwrite&&(t==212||t==214))addpulse<<<(N+255)/256,256>>>(g,u,cen[1],a2,b2,phase,t-212,R,mode==6&&t==214?-.01:.01);
    if(t<454){update<<<(N+255)/256,256>>>(g,u,p,N);swap(u,p);}
   }
  }
  for(int k=0;k<4;k++)disk<<<(size2+255)/256,256>>>(g,records+k*L,zero,dev+k*size2,cen[k+1]);
  CHECK(cudaMemcpy(host.data(),dev,4*size2*sizeof(double2),cudaMemcpyDeviceToHost));
  Totals sums[4];CHECK(cudaMemset(gpu,0,sizeof(sums)));
  for(int k=0;k<4;k++)measure<<<nb,256>>>(g,records+k*L,zero,gpu+k,cen[k+1],cen[k==0?0:1]);
  CHECK(cudaMemcpy(sums,gpu,sizeof(sums),cudaMemcpyDeviceToHost));
  for(int k=0;k<4;k++){
   printf("%d %d %d %d %.17g %.17g %.17g %.17g",blank,a,mode,times[k],cen[0].w,cen[1].w,cen[k+1].x,cen[k+1].w);
   for(double z:sums[k].a)printf(" %.17g",z);
   puts("");if(fwrite(host.data()+k*size2,sizeof(double2),size2,stdout)!=size2)return 2;
  }
  fflush(stdout);
 }
}
'''
Path('twopass.cu').write_text(s)
