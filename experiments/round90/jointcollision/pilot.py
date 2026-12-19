from run import *
from testcases import pilots
from math import asin
def get(i,stable=False):
    if stable:
        from stablecases import stable as configs
    else:configs=pilots
    L,q,e,s,pre,M,p,sy=configs()[i]
    buf=array('d',Path(('s' if stable else 'm')+f'{i}.bin').read_bytes());n=4*M*5*L
    assert len(buf)==n+36*9*5*L
    return buf[:n],buf[n:]
def V1(t):
    u=last=A
    for j in range(t+1):u,last=2*u-last+h*h*u*(.1*log(u*u)-1-12*(1+K)),u
    return abs(u)
def bound(e,S,V):
    # maximum Fourier-coefficient perturbation normalized by common cubic magnitude
    D1,D2,D3=[abs(1-exp(1j*tau*j/5)) for j in (2,1,3)]
    lo=min(map(abs,S));hi=max(map(abs,S))
    gap=max(abs(V*V/lo**2-1),abs(V*V/hi**2-1))
    r=[];weight={1:K,-1:K,5:1,-5:1}
    for d in (10,6,2,-2,-6):
        g3=g4=g5=lead=0
        for k in weight:
            if d-k not in weight:continue
            a=e*h*h*weight[k];b=e*h*h*weight[d-k]
            assert lo>a+b
            lead+=a*a*b/(40*V**2)
            g3+=gap*(D1*a*a*b+D2*a*b*b)/(40*V**2)
            g4+=(D3*a**3*b+D2*a*b**3)/(120*lo**3)
            g5+=.02*(a+b)**5/(lo-a-b)**4
        v=2*(g3+g4+g5)/lead
        r.append(dict(d=d,cubic=2*g3/lead,quartic=2*g4/lead,higher=2*g5/lead,ratio=v,
                 angle=2*asin(min(v/D1,1))+asin(min(v/D2,1))))
    return dict(lo=lo,hi=hi,gap=gap,V=V,groups=r,worst=max(x['angle'] for x in r))
def analyze(i,d=1,precision=None,stable=False):
    if stable:
        from stablecases import stable as configs
    else:configs=pilots
    S,x=get(i,stable)
    L,q,e,s,pre,M,p,sy=configs()[i];P=5*L
    D=1-exp(1j*tau*p*2/5);E=1-exp(1j*tau*p/5)
    bias=phase(D*D*E.conjugate())
    rows=[]
    for a in range(-1,5):
        for b in range(-1,5):
            active=a>=0 and b>=0
            k=q*a*b%5 if active else None
            base=amplitude(e,b,pre)*M/100 if active else None
            row=dict(a=a,b=b,k=k,right=0,absent=0,early=0,minmag=1e100,weak=0,maxerr=0,magerror=0)
            for t in range(3):
                y=curve(x,P,a,b,t,d)
                if precision!=None:y=[round(v,precision) for v in y]
                for j,(z,v) in enumerate(zip(coeff(y,L,1),coeff(y,L,2))):
                    m=min(abs(z),abs(v))
                    ok=m>1e-10
                    if t<2:
                        row['early']+=ok
                        continue
                    phi=phase(-z*z*v.conjugate())
                    label=3*round(5*phi/tau)%5 if ok else None
                    row['right']+=label==k
                    row['absent']+=not ok
                    row['minmag']=min(row['minmag'],m);row['weak']=max(row['weak'],m)
                    if not j:row['first']=[label,abs(z),abs(v),phi]
                    if active and p:
                        row['maxerr']=max(row['maxerr'],abs(phase(exp(1j*(phi-2*tau*k/5-bias)))))
                        row['magerror']=max(row['magerror'],abs(abs(z)/(base*abs(D))-1),abs(abs(v)/(base*abs(E))-1))
            rows.append(row)
    live=[r for r in rows if r['k']!=None];blank=[r for r in rows if r['k']==None]
    return dict(i=i,config=configs()[i],origins=P,bias=bias,fail=25*P-sum(r['right'] for r in live),
                blank=11*P-sum(r['right'] for r in blank),silent=sum(r['absent'] for r in live),
                good=sum(r['right']==P for r in live),early=sum(r['early'] for r in rows),
                maxerr=max(r['maxerr'] for r in live),magerror=max(r['magerror'] for r in live),
                minimum=min(r['minmag'] for r in live),blankmax=max(r['weak'] for r in blank),
                bound=bound(e,S,V1(pre)) if p==1 and sy==0 else None,rows=rows)
if __name__=='__main__':
    for line in Path('pilot.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    out=[]
    for i in range(len(pilots())):
        r=analyze(i);out.append(r)
        print(i,r['config'],r['fail'],r['blank'],r['early'],r['silent'],*[f'{r[k]:.4g}' for k in ('maxerr','magerror','minimum','blankmax')],round(r['bound']['worst'],4) if r['bound'] else '-',flush=True)
    Path('pilot.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
