from pathlib import Path
s=Path('base.cu').read_text().replace('Wave wave[7];','Wave *wave;')
s=s.replace('k<7','k<32').replace('Wave w=r.wave[k]','Wave w=r.wave[32*row+k]').replace('v[w.i]*v[w.j]*','')
s=s.replace('E+=blockIdx.y*(gridDim.x+1);','E+=blockIdx.y*r.N;')
s=s[:s.index('    if(i==0) E')] + '''    if(valid)E[i]=value;
}
''' + s[s.index('void run('):]
s=s.replace('std::vector<double> values(12*(G+1));','''std::vector<double> values(12*N),sv(12*N);
   std::vector<int> classes(N,5);
   classes[0]=0;
   for(int i=1;i<=8;i++)classes[i]=i==4?1:2;
   Wave buf[384];
   for(int i=0;i<384;i++){
      auto &w=buf[i];
      if(scanf("%d%lf%lf%lf%lf",&w.k,&w.a,&w.b,&w.c,&w.d)!=5)exit(4);
      classes[w.k]=3+(i%2);
   }
   CK(cudaMalloc(&r.wave,sizeof(buf)));
   CK(cudaMemcpy(r.wave,buf,sizeof(buf),cudaMemcpyHostToDevice));''')
s=s[:s.index('      CK(cudaMemcpy(values')] + r'''      smooth<<<grid,64,0,stream>>>(r,x,s,b);
      CK(cudaStreamSynchronize(stream));
      CK(cudaMemcpy(values.data(),E,12*N*sizeof(double),cudaMemcpyDeviceToHost));
      CK(cudaMemcpy(sv.data(),s,12*N*sizeof(double),cudaMemcpyDeviceToHost));
      for(int j=0;j<12;j++){
         long double e[6]={},U=0.;
         auto v=&sv[j*N];
         double maxv=0.;
         for(int i=0;i<N;i++){
            int label=std::min(i,N-i);
            e[classes[label]]+=values[j*N+i];
            double a=v[i],z=a/r.n, d1=a-v[i+1<N?i+1:0],d5=a-v[i+5<N?i+5:i+5-N];
            double m1=a-v[i?i-1:N-1],m5=a-v[i>=5?i-5:i-5+N];
            double M=1.5*(r.K*(d1*d1+m1*m1)+r.H*(d5*d5+m5*m5));
            U+=-r.gamma*a/sqrt(1+a*a)*M+a*a*z*z*z*z/6;
            maxv=std::max(maxv,fabs(a));
         }
         cd Z,P;
         CK(cudaMemcpy(&Z,y+2*j*N+4,sizeof(Z),cudaMemcpyDeviceToHost));
         CK(cudaMemcpy(&P,y+(2*j+1)*N+4,sizeof(P),cudaMemcpyDeviceToHost));
         printf("%d %d %d",r.id,j,periods);
         for(auto a:e){
             if(!std::isfinite(a))exit(4);
             printf(" %.20Lg",a);
         }
         printf(" %.20Lg %.17g %.17g %.17g %.17g %.17g\n",r.n*r.n*U/N,Z.x/N,Z.y/N,P.x/N,P.y/N,maxv);
      }
''' +s[s.index('      fflush(stdout);'):]
s=s.replace('CK(cudaFree(y));','CK(cudaFree(y));CK(cudaFree(r.wave));')
s=s[:s.index('    for(auto &v:r.wave')] + '''    if(time(nullptr)>=limit)exit(9);
''' + s[s.index('    run(r,horizon,limit);'):]
Path('transfer.cu').write_text(s)
