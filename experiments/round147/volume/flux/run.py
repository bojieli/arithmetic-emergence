import sys
from pathlib import Path
sys.path.insert(0,str(Path('..').resolve()))
from design import *
from analysis import timing,read
from free import bands
from tempfile import TemporaryDirectory
import time,subprocess
keys=['charge','drift','flux']
def decode(file):
    out=[]
    for line in file.read_text().splitlines():
        t,c,*x=map(float,line.split())
        out.append(dict(t=t,circQ=c,paths={k:dict(x=x[3*i],signal=complex(*x[3*i+1:3*i+3])) for i,k in enumerate(keys)}))
    return out
def trial(exe,d,L):
    c=config(d,L,0.,0.,L//5,32,True)
    B=None;a=None
    out={}
    for k in (0.,.125,.20):
        c=config(d,L,k,0.,L//5,32,True)
        file=Path(f'd{d}L{L}k{int(k*1000)}.data')
        if not file.exists():
            if B==None:B=bands(c)
            text=' '.join(map(str,sequence(c)))+'\n'+B
            file.write_text(subprocess.check_output([exe],input=text,text=True))
        b=decode(file)
        if L==120:
            ref=read(dict(c,T=60 if d==2 else 32),f"../h{9 if d==2 else 10}k{int(k*1000)}g0",True)[0]
            err=max(abs(p['paths'][r][y]-q['paths'][r][y])for p,q in zip(b,ref) for r in keys[:2] for y in ('x','signal'))
            assert err<1e-7,err
        else:err=None
        if not k:
            a=b
            continue
        z={key:timing(c,a,b,key) for key in keys}
        q,f,v=[z[key]['moving']['end'] for key in keys]
        print(d,L,k,*[round(x,6)for x in (q,f,v,q-v,f-v)],*[round(z[key]['samples'][-1]['ratio'],6) for key in keys],flush=True)
        out[int(k*1000)]=dict(d=d,L=L,k=k,labels=z,error=err,circular_minus_flux=q-v,drift_minus_flux=f-v,circular_start_minus_flux=z['charge']['moving']['start']-c['origin'],resultant=min(q['circQ']for q in b))
    return out
if __name__=='__main__':
    with TemporaryDirectory() as td:
        exe=td+'/flux'
        subprocess.run(['c++','-std=c++17','-O3','transport.cpp','-o',exe],check=True)
        out=[]
        for L in (120,60,90,180,240,360):
            for d in (2,8):out.extend(trial(exe,d,L).values())
        Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
