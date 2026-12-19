from free import bands
from ball import basis
from observer import read
from settings import *
from tempfile import TemporaryDirectory
from functools import lru_cache
import subprocess,time,sys
@lru_cache(maxsize=3)
def spectral(d,L,M):
    c=config(d,L,0.,0.,M)
    return bands(c),basis(c)
if __name__=='__main__':
    with TemporaryDirectory()as tmp:
        for exe in ('free','sphere'):
            subprocess.run(['c++','-O3','-std=c++17',exe+'.cpp','-o',tmp+'/'+exe],check=True)
        for phase in map(int,sys.argv[1:]):
            for name,c in jobs(phase).items():
                if c['gamma']:continue
                start=time.monotonic()
                B,G=spectral(c['d'],c['period'],c['M'])
                seq=lambda c:' '.join(map(str,sequence(c)))+'\n'
                def call(exe,s):return subprocess.check_output([tmp+'/'+exe],input=s,text=True)
                if not Path(name+'.spec').exists():Path(name+'.spec').write_text(call('free',seq(c)+B))
                r,_=read(c,name,True)
                print(name,'line',round(time.monotonic()-start,1),flush=True)
                if Path(name+'.ball').exists():continue
                data={}
                for t in (29.4,30.3,34.3,38.4,39.3):
                    obs=r[round(t*10)]
                    loc=['nominal','axis','charge','intensity','projected']
                    centers=[obs['paths'][z]['x']for z in loc]
                    rows=call('sphere',seq(dict(c,steps=round(t/c['h'])))+' '.join(map(str,centers))+'\n'+G).splitlines()
                    assert max(abs(x/obs[k]-1)for x,k in zip(map(float,rows[0].split()),'IQP'))<1e-7
                    data[str(t)]={k:dict(zip(['center','intensity','charge','momentum','negative'],map(float,v.split())))for k,v in zip(loc,rows[1:])}
                Path(name+'.ball').write_text(json.dumps(data,indent=1)+'\n')
                print(name,'all',round(time.monotonic()-start,1),min(min(q['charge']['intensity'],q['charge']['charge'])for q in data.values()),flush=True)
