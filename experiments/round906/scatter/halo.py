from pathlib import Path
src=Path('charged.cpp').read_text().replace('Row&Y,V&B,int n)', 'Row&Y,V&B,int n,bool subtract)').replace('graph(B,mb);','''graph(B,mb);
 if(subtract){
   V halo(L,1.);
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)halo[i]+=F.f[k*L+i]*wt[k]/125.;
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)mb[k*L+i]*=halo[i]*halo[i];
 }''').replace('Y,B,n);','Y,B,n,true);').replace('Z,C,n);','Z,C,n,false);')
Path('sub.cpp').write_text(src)
s=Path('charged.py').read_text().replace("'./charged'","'./sub'").replace("f'charged{code}_","f'sub{code}_")
Path('sub.py').write_text(s)
