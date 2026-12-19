"""CPU replay on neutral traces. Generation order is scored only after decoding."""
from pathlib import Path
from math import log,fsum,tau
import cmath,struct,json,tempfile,subprocess
X,P,L=40,60,12
def read(trace):
    cells=[]
    for p,a,b,c,x,y,r,s in struct.iter_unpack('=8d',trace):
        field=lambda v:v*(.1*log(v*v)-1)
        cells.append(((b-2*a+p)/.04-y-field(a),x,(c-2*b+a)/.04-s-field(b),r,b))
    def dot(x,y):return fsum(a*b for a,b in zip(x,y))
    def sub(x,y,r):return [a-r*b for a,b in zip(x,y)]
    def residual(x,y):return sub(x,y,dot(x,y)/dot(y,y))
    U,V,S,T,_=zip(*cells[:2*P*X])
    # Modified Gram–Schmidt followed by residual ratios
    W=residual(T,V)
    m=residual(residual(U,V),W)
    n=residual(residual(S,V),W)
    ratio=dot(m,n)/dot(m,m)
    r=sub(T,V,ratio);k=dot(r,sub(S,U,ratio))/dot(r,r)
    y=[0.]*P
    for j,(u,v,s,t,b) in enumerate(cells[2*P*X:]):
        d=(s-k*t)-ratio*(u-k*v)
        y[(j//X)%P]+=.04*abs(b)/35.20998364864988*d*(1-2.5*d/b)
    out=[];weak=[]
    for start in range(P):
        z,t=[2/L*sum(y[(start+j)%P]*cmath.exp(-1j*tau*r*j/L) for j in range(L)) for r in (1,2)]
        m=min(abs(z),abs(t));weak.append(m)
        out.append(3*round(5*cmath.phase(-z*z*t.conjugate())/tau)%5 if m>1e-10 else None)
    return dict(predicted=out,ratio=ratio,kappa=k,minimum=min(weak),maximum=max(weak))
def run():
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/neutral'
        subprocess.run(['c++','-std=c++17','-O3','neutral.cpp','-o',exe],check=True)
        with subprocess.Popen([exe],stdout=subprocess.PIPE) as proc:
            predictions=[read(proc.stdout.read(6*P*X*8*8)) for _ in range(36)]
            assert not proc.stdout.read() and proc.wait()==0
    for i,r in enumerate(predictions):
        a,b=divmod((17*i+7)%36,6)
        r['expected']=2*(a-1)*(b-1)%5 if a*b else None
        r['errors']=sum(v!=r['expected'] for v in r['predicted'])
    return dict(fail=sum(r['errors'] for r in predictions if r['expected']!=None),
          blank=sum(r['errors'] for r in predictions if r['expected']==None),
          kerr=max(abs(r['kappa']-.20890894205034952*1.00022) for r in predictions),
          rerr=max(abs(r['ratio']-.938) for r in predictions),
          minimum=min(r['minimum'] for r in predictions if r['expected']!=None),
          blankmax=max(r['maximum'] for r in predictions if r['expected']==None),rows=predictions)
if __name__=='__main__':
    d=run();print({k:v for k,v in d.items() if k!='rows'})
    Path('blind.json').write_text(json.dumps(d,indent=1,allow_nan=False)+'\n')
