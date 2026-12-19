from pathlib import Path
s=Path('../../round1285/finite/finite.cu').read_text()
s=s.replace('x(5*L),p(5*L)','x(2*L),p(2*L)').replace('for(int c=0;c<4;c++){\n    double eps','for(int c=0;c<1;c++){\n    double eps').replace('dim3 grid((L+127)/128,5)','dim3 grid((L+127)/128,2)')
s=s[:s.index('   bool whole=')]+r'''   int radius=lround(10/h);
   for(int b=0;b<2;b++){
    int offset=b*L;
    CK(cudaMemcpy(x.data()+offset,a+offset,(radius+2)*125*sizeof(double),cudaMemcpyDeviceToHost));
    printf("%.1f %d",t*dt,b);
    double proj[4]={};
    for(int j=0;j<125;j++){
     double w[]={r0[j%25],i0[j%25],r1[j%25],i1[j%25]};
     for(int m=0;m<4;m++)proj[m]+=x[offset+125+j]*w[m]/(125*h);
    }
    for(double u:proj)printf(" %.16g",u);
    for(int i=radius-1;i<=radius+1;i++)for(int j=0;j<125;j++)
     printf(" %.17g",1+x[offset+125*i+j]/(i*h));
    puts("");
   }
  }
''' +s[s.index('  if(t==lround(T/dt))break;'):]
Path('passive.cu').write_text(s)
