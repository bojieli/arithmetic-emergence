from pathlib import Path
src=Path('charged.cpp').read_text().replace('Row S,R,Y,Z;','Row S,R,Y,Z,U,K; V q(N*L),a(N*L),b(N*L),v(N*L);').replace('translate(R,B);','translate(R,B);')
src=src.replace('translate(Y,C,code&2);','''for(int i=0;i<N*L;i++)K.f[i]=Y.f[i]-U.f[i];
  translate(K,C,code&2);
  graph(U.f,q);graph(S.f,a);graph(B,b);
  for(int i=0;i<N*L;i++)v[i]=B[i]*S.f[i];
  graph(v,K.f);
  for(int i=0;i<N*L;i++)q[i]+=K.f[i]+a[i]*B[i]+b[i]*S.f[i];
  U.step(q,n);''')
Path('born.cpp').write_text(src)
s=Path('charged.py').read_text().replace("'./charged'","'./born'").replace("f'charged{code}_","f'born{code}_")
Path('bornrun.py').write_text(s)
