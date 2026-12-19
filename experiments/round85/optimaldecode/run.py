import math,cmath,json,subprocess,tempfile,hashlib
from pathlib import Path
from itertools import product
def simulate():
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'test'
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','wave.cpp','-o',str(exe)],check=True)
        return iter(subprocess.check_output([str(exe)]).decode().splitlines())
def score(D,q,cutoff):
    out={}
    for name,times in [('scheduled',[21]),('late',list(range(216,256))),('all',list(range(2,256)) )]:
        h=w=m=solo=flat=na=ns=nf=0;min_active=math.inf;max_control=0
        for (a,b),z in D.items():
            for t in times:
                s=z[t];mag=abs(s)
                if min(a,b)<0:
                    ns+=1;solo+=mag>cutoff;max_control=max(max_control,mag);continue
                if not q and a:
                    nf+=1;flat+=mag>cutoff;continue
                label=3*round(cmath.phase(s*s)*5/math.tau)%5
                target=a*b*pow(q,-1,5)%5 if q else 0
                na+=1;min_active=min(mag,min_active)
                if mag<=cutoff:m+=1
                elif label==target:h+=1
                else:w+=1
        out[name]=dict(active=na,hits=h,wrong=w,missed=m,controls=ns,false=solo,flat=nf,flat_false=flat,
                       min_active=min_active,max_control=max_control)
    return out
def run():
    for line in Path('protocol.sha256').read_text().splitlines():
        h,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
    from fractions import Fraction as F
    from itertools import permutations
    moments=[F(0)]*4
    for start,f in (((3,3,1),F(293,1245)),((4,1,0),F(41,498)),((4,2,1),F(1699,2490))):
        orbit={tuple(sign[j]*v[j] for j in range(3)) for v in permutations(start) for sign in product((1,-1),repeat=3)}
        for x,y,z in orbit:
            assert (x+y+z)%2==1
            for j,k in enumerate((1,x*x,x**4,x*x*y*y)):moments[j]+=F(15,2)*f*k/len(orbit)
    assert 2*moments[0]==15 and moments[1]/50==F('1.01') and moments[2]==3*moments[3]
    stream=simulate();out=[]
    for q in (0,1,2,4):
        W=E=0;D={}
        for a,b in product(range(-1,5),repeat=2):
            y=D[a,b]=[]
            for t in range(256):
                u,v=(complex(*list(map(float,next(stream).split()))[:2]) for _ in range(2))
                W=max(W,abs(u-v));y.append(u)
                if min(a,b)>=0 and q:
                    label=a*b*pow(q,-1,5)%5
                    E=max(E,abs(u-D[a,0][t]*cmath.exp(1j*math.tau*label/5)),abs(D[a,0][t].imag))
        assert max(E,W)<1e-10
        tests={str(c):score(D,q,c) for c in (1e-9,2e-10,1e-12)}
        out.append(dict(q=q,parity=W,covariance=E,tests=tests,
                        scheduled={str(k):[z[21].real,z[21].imag] for k,z in D.items()}))
        print(q,tests['1e-09']['scheduled'],tests['1e-09']['all'])
    assert next(stream,None) is None
    return out
if __name__=='__main__':Path('results.json').write_text(json.dumps(run(),indent=1,allow_nan=False)+'\n')
