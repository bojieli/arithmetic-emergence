from pathlib import Path
from run import names
import run
from concurrent.futures import ThreadPoolExecutor
src=Path('run.py').read_text().split("if __name__")[0].replace('if name==\'rev\':','''if name in ('w02','w05'):q,p=native(1+float(name[-2:])/100)
    if name=='pulse':
        # R=30 neutral outgoing pulse u=r(X-1) with odd extension
        f=np.exp(-.5*((r-30)/5)**2)*.4
        q+= (f/np.maximum(r,h))[:,None,None]
        p+= ((r-30)/25*f/np.maximum(r,h))[:,None,None]
    if name=='rev\':''')
exec(src)
if __name__=='__main__':
    with ThreadPoolExecutor(6) as pool:
        jobs=[(n,1,.05,600,600,.08,12000) for n in ['w02','w05','pulse']]
        jobs += [(n,h,dt,edge,L,c,12000) for h,dt,edge,L,c in [(1,.025,600,600,.08),(.5,.05,600,600,.08),(1,.05,1200,1400,.01)] for n in ['wide','g25','g100']]
        jobs += [(n,1,.05,600,600,.08,50000) for n in ['wide','g25','g100']]
        list(pool.map(run,jobs))
