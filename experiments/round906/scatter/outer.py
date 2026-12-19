from pathlib import Path
s=Path('charged.cpp').read_text().replace('Row&Y,V&B,int n)', 'Row&Y,V&B,int n,bool subtract)').replace('graph(B,mb);','''graph(B,mb);
 if(subtract){
   V halo(L,1.),my(N*L);
   graph(Y.f,my);
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)halo[i]+=F.f[k*L+i]*wt[k]/125.;
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)mb[k*L+i]+=fmin(1.,fmax(0.,(i*h*.712768189823743-120.)/20.))*(halo[i]*halo[i]-1)*my[k*L+i];
 }''').replace('Y,B,n);','Y,B,n,true);').replace('Z,C,n);','Z,C,n,false);')
Path('outer.cpp').write_text(s)
s=Path('charged.py').read_text().replace("'./charged'","'./outer'").replace("f'charged{code}_","f'outer{code}_")
Path('outerrun.py').write_text(s)
