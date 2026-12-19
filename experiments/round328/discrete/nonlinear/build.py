from pathlib import Path
s=Path('parent.cu').read_text().replace('n=SIDE,d=REF,V=n*n*n','n=5,d=REF,V=n*n*SIDE')
s=s.replace('int coord=i/stride%n;','int width=axis==2?SIDE:n;int coord=i/stride%width;').replace('if(step<0)j+=n;','if(step<0)j+=width;').replace('if(step>=int(n))j-=n;','if(step>=width)j-=width;')
s=s[:s.index('__global__ void start')]+Path('init.cu').read_text()+s[s.index('__global__ void meanq'):]
s=s.replace('void finish(double*p,const double*F)','void finish(double*p,const double*F,double*out)').replace('p[z*V+i]=v;', 'p[z*V+i]=v;if(!i)out[z]=v;')
s=s.replace('char tag[8];double A;int nl;','''char tag[8];double A;int nl,mode;
 constexpr int count=5*(160*d+1);double *out;double host[count];
 OK(cudaMalloc(&out,8*count));''')
s=s.replace('scanf("%5s%lf%d",tag,&A,&nl)==3','scanf("%5s%lf%d%d",tag,&A,&nl,&mode)==4')
s=s.replace('start<<<NB,BS>>>(q,p,A);','start<<<NB,BS>>>(q,p,A,mode,out);').replace('start %s %.4f %d\\n",tag,A,nl','start %s %.4f %d %d\\n",tag,A,nl,mode')
s=s.replace('t<160*d+2','t<160*d').replace('finish<<<NB,BS>>>(p,F);','finish<<<NB,BS>>>(p,F,out+5*(t+1));')
s=s[:s.index('   int T=20*d')] + '''  }
  int fault;OK(cudaMemcpyFromSymbol(&fault,bad,4));if(fault)return 4;
  OK(cudaMemcpy(host,out,8*count,cudaMemcpyDeviceToHost));
  if(fwrite(host,8,count,stdout)!=count)return 1;
 }
}
'''
Path('model.cu').write_text(s)
p=Path('original.py').read_text()
p=p[:p.index("gpu,host,deadline=")]+"""gpu,host,deadline=5,'cloudml2',(6,24)
"""+p[p.index('cut=int'):]
p=p[:p.index("if mode=='R308':")]+"""options,_,args=sp.check_output(['python3','config.py',tag],text=True).partition('\\n')
n,d=options.split();more=''
"""+p[p.index("raw=Path"):]
p=p[:p.index(" if len(sys.argv)>3:")]+p[p.index(" track.write_text(tmp)"):]
p=p.replace('timeout=75','timeout=300')
Path('detached.py').write_text(p)
