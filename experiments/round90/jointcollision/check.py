from pilot import *
from stablecases import stable as configs
import tempfile,subprocess
def independent(i,exe,stable):
    L,q,e,s,pre,M,p,sy=configs()[i]
    if sy:return None
    S,x=get(i,stable);P=5*L
    observed=array('d',subprocess.check_output([exe,*map(str,(L,q,e,M,p))],input=S.tobytes()))
    assert len(observed)==25*P
    checks=[]
    for d in (1,2):
        errors=[];truth=[]
        for a in range(5):
            for b in range(5):
                j=(5*a+b)*P
                y=curve(x,P,a,b,2,d);u=observed[j:j+P]
                truth.extend(u)
                errors.extend(v-w for v,w in zip(y,u))
        checks.append(dict(d=d,maximum=max(map(abs,errors)),rms=(fsum(t*t for t in errors)/len(errors))**.5,
                    relative=(fsum(t*t for t in errors)/fsum(t*t for t in truth))**.5 if any(truth) else None))
    return checks
def summary(fmt):
    r=fmt.copy()
    del r['rows']
    return r
if __name__=='__main__':
    for line in Path('stable.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    out=[]
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/contact'
        subprocess.run(['c++','-std=c++17','-O3','contact.cpp','-o',exe],check=True)
        for stable in (False,True):
            for i in range(len(configs()) if stable else len(pilots())):
                r=analyze(i,stable=stable)
                narrow=analyze(i,d=2,stable=stable)
                cmp=independent(i,exe,stable)
                out.append(dict(stable=stable,i=i,raw=r,narrow=summary(narrow),profiles=cmp))
                print(int(stable),i,r['fail'],r['blank'],r['early'],r['silent'],*[f'{r[k]:.3g}' for k in ('maxerr','magerror','minimum','blankmax')],narrow['fail'],narrow['blank'],round(r['bound']['worst'],3) if r['bound'] else '-',*[f"{t['maximum']:.2g}" for t in (cmp or [])],flush=True)
    Path('check.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
