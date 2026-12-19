from pathlib import Path
s=Path('../../round311/pairs/triad.cu').read_text()
s=s.replace('Wave wave[7];','Wave wave[7]; double ratio[12][4];')
s=s[:s.index('   int variant=row%6')]+'''   double a=r.ratio[row][0],u=r.ratio[row][1];
   double v[4]={a,u,u,1};
'''+s[s.index('   x+=row*r.N;'):]
s=s.replace('if(k==2&&variant>=4){double z=c;c=-s;s=z;}','''if(k==2){
        double z=c;c=c*r.ratio[row][2]-s*r.ratio[row][3];s=s*r.ratio[row][2]+z*r.ratio[row][3];
     }''')
s=s.replace('    run(r,horizon,limit);','''    for(auto &a:r.ratio)for(auto &v:a)if(scanf("%lf",&v)!=1)exit(4);
    run(r,horizon,limit);''')
# Store global Q and instantaneous interaction term for each launch, before evolving.
s=s.replace('      traces<<<12,8,0,stream>>>(r,y,spec);','''      traces<<<12,8,0,stream>>>(r,y,spec);
      if(!periods){
         score<<<grid,64,0,stream>>>(r,y,E);
         smooth<<<grid,64,0,stream>>>(r,x,s,b);
      }''')
s=s.replace('      for(int row=0;row<12;row++){','''      std::vector<double> initial;
      if(!periods){
         CK(cudaMemcpy(values.data(),E,12*(G+1)*sizeof(double),cudaMemcpyDeviceToHost));
         initial.resize(12*N);
         CK(cudaMemcpy(initial.data(),s,12*N*sizeof(double),cudaMemcpyDeviceToHost));
      }
      for(int row=0;row<12;row++){''')
s=s.replace('          printf("\\n");','''          if(!periods){
              long double Q=0.,U=0.;
              for(int j=0;j<G;j++)Q+=values[row*(G+1)+j];
              for(int j=0;j<N;j++){
                 long double v=initial[row*N+j],M=0.;
                 for(int k:{-5,-1,1,5}){
                     long double d=v-initial[row*N+(j+k+N)%N];
                     M+=1.5L*(abs(k)==5?r.H:r.K)*d*d;
                 }
                 U+=-r.gamma*v/sqrtl(1+v*v)*M+powl(v,6)/(6*powl(r.n,4));
              }
              printf(" %.20Lg %.20Lg",Q,U/N);
          }
          printf("\\n");''')
Path('triad.cu').write_text(s)
