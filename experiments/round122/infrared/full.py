from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
src=Path('../../round119/affinestability/escape.cpp').read_text().split('int main()')[0]
def edit(x,y):
 global src
 assert src.count(x)==1,x
 src=src.replace(x,y)
edit('double gam){','double gam,int alpha){\n double mu2=alpha?(25+K)/pow(W,2*alpha):0,maxmean=0,sources=0;')
edit('100*W','W*W*W')
edit('mod(x,10)*10+mod(y,10)','mod(x,W)*W+mod(y,W)')
edit('x<10','x<W')
edit('y<10','y<W')
edit('id(5,5,W/2,0)','id(W/2,W/2,W/2,0)')
edit('gam*(l+F[i])','gam*(l+F[i])-mu2*(s[j]-L(s,5*j,5)/C)')
edit('cum+=dt*gam*g[t%4]*source/V;','sources+=dt*gam*g[t%4]*source/V;cum+=dt*g[t%4]*(gam*source/V-mu2*current);')
edit('current=sum/V;','current=sum/V;maxmean=max(maxmean,abs(current));')
edit('printf("%d','printf("%d %.9g %.9g %.9g ",alpha,mu2,maxmean,sources);printf("%d')
src+='''
int main(){
 puts("alpha mu2 max_mean total_drive N amp offset eps gamma tick peak mean W balance_error early_local early_tick late_local late_tick");
 for(int N:{10,20})for(int i:{0,1,2})run(N,.4,0,1,.001,i);
 for(int i:{0,1,2})run(10,.4,.25,1,.001,i);
}
'''
with TemporaryDirectory() as d:
 f=Path(d)/'test.cpp'
 f.write_text(src)
 sp.run(['c++','-std=c++17','-O3',f,'-o',f.with_suffix('')],check=True)
 with open('full.txt','w') as out:sp.run([f.with_suffix('')],stdout=out,check=True)
