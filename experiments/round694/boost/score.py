import numpy as np
from pathlib import Path
def score(path):
 z=np.loadtxt(path,skiprows=1)
 for t in np.unique(z[:,0]):
    for R in [80,120,160]:
        a=z[(z[:,0]==t)&(z[:,1]==R)]
        if len(a)!=8:continue
        E,S,H,Y,N,cor=a[0,5:11]
        w,x,y,b,naive,u,v,h=a[:,11]
        lim=(4*b-y)/3
        d=(4*y-x)/3
        yield [t,R,E,S,H,N,lim,(S-lim)/E*1e6,*list(1e6/E*np.array([lim-E-H,lim-E-H-cor,d-lim,naive-lim,v-y,u-x,h-y,np.max(abs(a[:,12])),x-lim,w-lim,(4*x-w)/3-lim,naive-N]))]
def show(scope=''):
 rows={}
 for p in sorted(Path('.').glob(scope+'*_*.txt')):
    if p.name.startswith('late') and not scope:continue
    if not p.name.startswith(('late','sel','rnd')):continue
    if p.stat().st_size<1024:continue
    a=np.array(list(score(p)))
    if not len(a):continue
    rows[p.stem]=a
    print(p.name,len(a),'max raw corrected dlim untilted nquad.01 nquad.02 halfR even v.02 v.04 dlim.02 naive-N')
    print(*np.max(abs(a[:,8:]),0).round(6))
    if p.stem.endswith('1_.0625'):
        print('t R E S Hp3 naive Idirect ppm(S−I) ppm(err) ppm(err4) ppm(errV) ppm(untilt−I)')
        for q in a:
            print(*q[:12].round(7))
 return rows
if __name__=='__main__':show();show('late')
