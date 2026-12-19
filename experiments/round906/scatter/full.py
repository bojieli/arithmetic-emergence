from pathlib import Path
src=Path('scatter.cpp').read_text()
src=src[:src.index('void translate')] + '''
void translate(Row&F,V&B,bool full){
 V a(L),b(L);
 if(!full)for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=F.f[k*L+i]*wt[k]/125.;
 for(int k=0;k<(full?N:1);k++){
  if(full)copy(F.f.begin()+k*L,F.f.begin()+(k+1)*L,a.begin());
'''+src[src.index(' for(int i=1;i<L;i++)b[i]'):]
src=src.replace('B[0]','B[k*L]').replace('i++)B[i]=','i++)B[k*L+i]=').replace('void evolve',' if(!full)for(int k=1;k<N;k++)copy(B.begin(),B.begin()+L,B.begin()+k*L);\n}\nvoid evolve')
src=src.replace('w(N*L);','w(N*L),mb(N*L);\n graph(B,mb);').replace('Y.f[j]+B[i]','Y.f[j]+B[j]').replace('+x*w[j];','+x*w[j]-mb[j];').replace('V B(L),C(L);','V B(N*L),C(N*L);\n int code=atoi(argv[6]);').replace('translate(R,B);translate(Y,C);','translate(R,B,code&1);translate(Y,C,code&2);').replace('fwrite(B.data(),8,1,stdout);fwrite(C.data(),8,1,stdout);','for(auto v:{B.data(),C.data()})for(int k=0;k<N;k++)fwrite(v+k*L,8,1,stdout);')
Path('charged.cpp').write_text(src)
src=Path('run.py').read_text().replace('pre=[]','code=int(sys.argv[4]);pre=[]').replace("'./scatter'","'./charged'").replace('str(D)]','str(D),str(code)]').replace('R,Z,S,Y=z[:,:-2].reshape(T+1,4,65)','R,Z,S,Y,B,C=z.reshape(T+1,6,65)').replace(' B,C=z[:,-2:].T','').replace('Z+C[:,None]','Z+C').replace('Y+B[:,None]','Y+B').replace('trapezoid(C,t','trapezoid(C.mean(1),t').replace('),B,C])','),B.mean(1),C.mean(1)])').replace("f'forecast_","f'charged{code}_")
Path('charged.py').write_text(src)
