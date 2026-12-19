from pathlib import Path
s=Path('../../../round131/refined/model.cu').read_text()
i=s.index('__global__ void inject');j=s.index('double* alloc',i)
s=s[:i]+Path('sheet.inc').read_text()+s[j:]
i=s.index(' int T,cases;');j=s.index(' int guard=',i)
s=s[:i]+''' int T,cases;double amp,gamma,ar,ai,ac[5];
 if(scanf("%d%d%lf%lf%lf%lf",&T,&cases,&amp,&gamma,&ar,&ai)!=6)return 1;
 for(double&x:ac)if(scanf("%lf",&x)!=1)return 1;
 OK(cudaMemcpyToSymbol(cell,ac,sizeof(ac)));
'''+s[j:]
s=s.replace('double *partial=alloc(NC*NB),*output=alloc((40*REF+2)*NC);','double *output=alloc(301);')
s=s.replace('host((40*REF+2)*NC)','host(301)')
i=s.index('  if(t>=T){');j=s.index('  nonlinear<<<',i)
s=s[:i]+s[j:]
i=s.index('  int mode,sign,upper;')
s=s[:i]+'''  int distance,mode,sign;double scale;
  if(scanf("%d%d%d%lf",&distance,&mode,&sign,&scale)!=4)return 1;
  center=distance*5/2;
  sheet<<<NB,BS>>>(sq,sp,q,p,center,mode,sign*scale*.0002);
  for(int k=0;k<=300;k++){
   record<<<1,BS>>>(q,output+k,center);
   if(k<300)advance(T+k);
  }
  OK(cudaMemcpyFromSymbol(&guard,bad,4));
  if(guard)return 7;
  OK(cudaMemcpy(host.data(),output,host.size()*8,cudaMemcpyDeviceToHost));
  for(double x:host)if(!isfinite(x))return 4;
  fwrite(host.data(),8,host.size(),stdout);fflush(stdout);
  fprintf(stderr,"trial %d %d %d %g\\n",distance,mode,sign,scale);
 }
}
'''
Path('model.cu').write_text(s)
