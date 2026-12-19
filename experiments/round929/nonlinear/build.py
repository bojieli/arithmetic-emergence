from pathlib import Path
s=Path('../../round927/parity/mask.cpp').read_text().replace('V mask;', 'V mask;double amp;')
i=s.index(' if(source){')
j=s.index(' F.step(u,n);',i)
s=s[:i]+''' if(source){
    static V aa(N*L),bb(N*L),ma(N*L),mbb(N*L);
    for(int j=0;j<N*L;j++){
     double r=Y.f[j]+amp*B[j],x=r+F.f[j];aa[j]=x*(2+x);bb[j]=r*(2+r);
    }
    graph(aa,ma);graph(bb,mbb);
    for(int k=0;k<N;k++)for(int i=0;i<L;i++){
     int j=k*L+i;double r=Y.f[j]+amp*B[j],x=r+F.f[j];
     v[j]=(1-mask[i])*(.5*(1+x)*ma[j]-u[j])+mask[i]*(.5*(1+r)*mbb[j]);
    }
 }
''' + s[j:]
s=s.replace('mask.resize(L);','amp=atof(argv[10]);mask.resize(L);')
Path('finite.cpp').write_text(s)
s=Path('../../round927/parity/run.py').read_text().replace("'./mask'","'./finite'").replace('argv[5:8]','argv[5:9]').replace("f'mask{sys.argv[7]}_", "f'finite{sys.argv[8]}_{sys.argv[7]}_").replace('age(S,Y+B)','age(S,Y+float(sys.argv[8])*B)')
Path('run.py').write_text(s)
