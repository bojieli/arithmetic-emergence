from pathlib import Path
s=Path('../../round343/transfer/transfer.cu').read_text().replace('Wave *wave;','Wave *wave;int q;')
s=s.replace('   int v[4]={row<4?1:row<8?-1:0,(row&2)?-1:1,(row&1)?-1:1,1};','')
s=s.replace('k<32','k<11').replace('wave[32*row+k]','wave[11*row+k]').replace('384','132')
s=s.replace('for(int i=1;i<=8;i++)classes[i]=i==4?1:2;', 'for(int i=1;i<=2*r.q;i++)classes[i]=i==r.q?1:2;')
s=s.replace('classes[w.k]=3+(i%2);','if(i%11<10)classes[w.k]=3+(i%11%2);')
s=s.replace('*N+4,sizeof','*N+r.q,sizeof')
s=s.replace('"%d%d%d%lf",&r.id,&r.n,&r.N,&r.gamma)==4','"%d%d%d%lf%d%d",&r.id,&r.n,&r.N,&r.gamma,&r.on,&r.q)==6')
Path('alias.cu').write_text(s)
