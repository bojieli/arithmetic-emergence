from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from dispatch import *
import settings as s
from math import exp,hypot,fsum
root=base/'profiles'
shape_a=s.profile
panels=((6,36),(4,36),(8,26),(6,26))
def config_shape(key):
    if key=='A':s.profile=shape_a
    elif key=='B':s.profile=lambda q:shape_a(q)*(1-.5*(q/s.cut)**4)
    elif key=='C':s.profile=lambda q:exp(-.5*(q/.50)**2)
    else:raise ValueError(key)
    s.mean=fsum(w*(q*s.profile(q))**2*hypot(s.mass,s.speed*q)for q,w in s.points)/fsum(w*(q*s.profile(q))**2 for q,w in s.points)
    s.table.cache_clear()
    return s.mean
def cases_for(key,d,L):
    config_shape(key)
    return panel(d,L,[(mode,v,.032)for mode,v in (('rest',0.),('boost',.35),('boost',.20),('shift',.35),('boost',.275),('boost',.125))])
def run(gpu,pid):
    key={2:'B',3:'C'}[gpu]
    for line in (root/'plan.sha256').read_text().splitlines():
        sha,path=line.split()
        assert hashlib.sha256((root/path).read_bytes()).hexdigest()==sha
    if pid:
        while remain()>1200:
            try:os.kill(pid,0)
            except ProcessLookupError:break
            time.sleep(15)
    if remain()<1200:return
    for row in batches():
        n,c=row[gpu-2]
        assert (base/(n+'.bin')).exists(),n
    call=runner(gpu,base/'clock.cu')
    folder=root/key;folder.mkdir(exist_ok=True)
    for d,L in panels:
        cases=cases_for(key,d,L)
        for name,c in cases.items():
            if remain()<1200:return
            assert c['mean']==s.mean
            call(str(folder/name),c)
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]))
