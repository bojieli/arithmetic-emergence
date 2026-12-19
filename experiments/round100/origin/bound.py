"""Conditional bound for the primary stationary, e=10 integer-carrier tests."""
from run import *
def bound():
    smin,smax=35.11,35.31
    ids=(0,1,2,*range(5,14))
    vals=array('d',Path('signs.bin').read_bytes())
    assert len(vals)==2*len(ids)
    assert smin<=min(vals) and max(vals)<=smax
    def gap(j):return max(abs((V/u)**j-1) for u in (smin,smax))
    def tail(j,x):return .06*x*x*(x/smin)**(j-2)/(1-x/smin)
    def solo(x):return x**5*gap(3)/(1600*V**3)+x**6/(1920*smin**4)+tail(7,x)
    def mixed(a,b):
        return (a*a*b+a*b*b)*gap(1)/(40*V)+gap(2)*(a*a*b*b/80+(a**3*b+a*b**3)/120)/V**2+tail(5,a+b)
    scale=2*H**2/V
    blank=scale*4*400*solo(.4)
    rows=[]
    for b,d in enumerate((10,6,2,-2,-6)):
        v={1:.4*K,-1:.4*K,5:.4,-5:.4}
        # Both the bound and the harmonics scale linearly with M.
        C=amplitude(100,10,b)
        err=scale*(400*solo(.4)+20*sum(mixed(v[i],v[d-i]) for i in v if d-i in v))
        rows.append(dict(b=b,nominal=C,lower=C-err,relative=err/C,phase=3*math.asin(err/C)))
    assert blank<1e-10 and all(r['lower']>1e-10 and r['phase']<tau/10 for r in rows)
    return dict(lo=min(vals),hi=max(vals),cases=[dict(index=i,lo=x,hi=y) for i,x,y in zip(ids,vals[::2],vals[1::2])],
                blank=blank,rows=rows)
if __name__=='__main__':
    r=bound();print(r['lo'],r['hi'],r['blank'],max(t['phase'] for t in r['rows']))
    Path('bound.json').write_text(json.dumps(r,indent=1,allow_nan=False)+'\n')
