from run import *
from calcases import calibrations
def ramp(t):return 1. if t>=32 else .5-.5*math.cos(math.pi*t/32)
def scorecal(i):
    c=calibrations()[i]
    M,L,q,t,s,sx,sy,sw,e,p,r,mod,sl,shape,dk,mv=c;P=5*L
    z=array('d',Path(f'c{i}.bin').read_bytes())
    assert len(z)==36*3*(P+5) and all(map(math.isfinite,z))
    out=[]
    for k in range(3):
        vals=[]
        for j in range(36):
            a,b=divmod(j,6);a-=1;b-=1
            idx=(3*j+k)*(P+5)
            kh,rh,err,signal,conditioning=z[idx:idx+5]
            y=z[idx+5:idx+5+P]
            row=dict(a=a,b=b,kappa=kh,ratio=rh,rms=err,scale=signal,separation=conditioning,
                         active=min(a,b)>=0,right=0,abstain=0,maxerr=0,weak=0,minimum=1e100)
            for m,(w,v) in enumerate(zip(coeff(y,L,1),coeff(y,L,2))):
                mag=min(abs(w),abs(v))
                phi=phase(-w*w*v.conjugate())
                expected=q*a*b%5 if row['active'] else None
                answer=3*round(5*phi/tau)%5 if mag>1e-10 else None
                if row['active']:row['maxerr']=max(row['maxerr'],abs(math.remainder(phi-2*tau*expected/5,tau)))
                row['right']+=answer==expected;row['abstain']+=answer==None
                row['minimum']=min(row['minimum'],mag);row['weak']=max(row['weak'],mag)
                if m==0:row['first']=[answer,phi,abs(w),abs(v)]
            vals.append(row)
        live=[r for r in vals if r['active']];blank=[r for r in vals if not r['active']]
        ratio=ramp(t+1)/ramp(t)*(1+sl)
        item=dict(i=i,config=c,precision=[None,12,11][k],origins=P,expectedratio=None if mv or s==0 else ratio,
            kerr=max(abs(r['kappa']-K*(1+dk)) for r in vals),
            rerr=max(abs(r['ratio']-ratio) for r in vals) if not mv and s else None,
            fail=25*P-sum(r['right'] for r in live),blank=11*P-sum(r['right'] for r in blank),
            silent=sum(r['abstain'] for r in live),flag=sum(r['rms']>1.e-11 for r in vals),
            minimum=min(r['minimum'] for r in live),blankmax=max(r['weak'] for r in blank),
            rms=max(r['rms'] for r in vals),maxerr=max(r['maxerr'] for r in live))
        if k==0:item['rows']=vals
        out.append(item)
    return out
if __name__=='__main__':
    for line in Path('cal.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    rows=[]
    for i in range(len(calibrations())):
        R=scorecal(i);rows.extend(R)
        r=R[0]
        print(i,r['fail'],r['blank'],r['flag'],*[f"{r[j]:.3g}" for j in ('rms','maxerr','kerr','blankmax')],f"{r['rerr'] or 0:.3g}",*[f"{w['fail']}/{w['blank']}/{w['flag']}" for w in R[1:]])
    Path('calibration.json').write_text(json.dumps(rows,indent=1,allow_nan=False)+'\n')
