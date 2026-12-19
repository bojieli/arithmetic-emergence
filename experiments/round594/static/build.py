from pathlib import Path
s=Path('../../round513/breath/outgoing.cpp').read_text()
s=s.replace('void force(bool tangent)','void force(bool tangent,bool changed)').replace('force(tangent);','force(false,mode!="native");')
i=s.index(' for(int c=0;c<C;c++){\n   int *z=nn[c];')
s=s[:i]+'''
 if(changed){
   for(int c=0;c<C;c+=5)for(int i=1;i<N;i++){
     d[c][i]=0;
     for(int k=0;k<5;k++)d[c][i]+=g[c+k][i]*.2;
   }
   for(int x=0;x<5;x++)for(int y=0;y<5;y++){
     int c=id(x,y,0);
     int p[4]={id(x+1,y,0),id(x-1,y,0),id(x,y+1,0),id(x,y-1,0)};
     int q[4]={id(x+2,y,0),id(x-2,y,0),id(x,y+2,0),id(x,y-2,0)};
     for(int i=1;i<N;i++){
       b[c][i]=0;
       for(int k=0;k<4;k++)b[c][i]+=(d[p[k]][i]-d[q[k]][i])/16;
     }
   }
 }
''' +s[i:]
s=s.replace('-x*M(g);','-x*(M(g)+(changed?b[c-c%5][i]:0));')
s=s[:s.index('   int k=round(4*r);')]+''' }
 if(mode=="mapped")for(int i=1;i<=N;i++){
  double mean[125]={};
  for(int c=0;c<C;c++)mean[c-c%5]+=u[c][i]/5;
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int z=0;z<5;z++)
   u[id(x,y,z)][i]+=mean[id(2*x,2*y,0)]-mean[id(x,y,0)];
 }
''' +s[s.index(' for(int s=0;'):]
Path('test.cpp').write_text(s)
p=Path('../../round501/rolling/prep.py').read_text().replace("glob.glob('raw*.npz')","glob.glob('alt_*_1000_4.npz')").replace("mode='pure' if f.endswith('1.npz') else ('weak' if d['w']>.4 else 'mixed')","mode='alt'+f.split('_')[1]")
Path('prep.py').write_text(p)
