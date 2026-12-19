from pathlib import Path
src=Path('charged.cpp').read_text().replace('Row&Y,V&B,int n)', 'Row&Y,V&B,int n,bool subtract)').replace('graph(B,mb);','''graph(B,mb);
 if(subtract){
   graph(F.f,m);
   for(int j=0;j<N*L;j++)v[j]=B[j]*F.f[j];
   graph(v,w);
   for(int j=0;j<N*L;j++)mb[j]+=(F.f[j]*mb[j]+m[j]*B[j]+w[j]);
 }''').replace('Y,B,n);','Y,B,n,true);').replace('Z,C,n);','Z,C,n,false);')
Path('shared.cpp').write_text(src)
s=Path('charged.py').read_text().replace("'./charged'","'./shared'").replace("f'charged{code}_","f'shared{code}_")
Path('sharedrun.py').write_text(s)
