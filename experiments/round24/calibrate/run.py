"""Standard library only. Embedded phase differences from round23/decode/results.json n=16, L=25,27,28."""
FIELD=[[-0.5226187037504832, -1.5691001186075157, -2.092662121275467], [-1.0380784588150573, -3.1312831286196645, 2.1049167128866673], [-1.5402382581181906, 1.6054382185699336, 0.0355275029422355], [-2.020562722474083, 0.08098731073963039, -2.010470985465569], [-2.471683113126587, -1.413387953207745, 2.2577597673815593], [-2.889117376707528, -2.868546329368426, 0.2843782161923508], [3.0181276767331213, 1.9986097348756, -1.6405790664357873], [2.6888419186437162, 0.6475673588777848, 2.7649345279965525], [2.414945061976337, -0.6517623760608637, 0.9515445685525767], [2.2060967307812964, -1.8984440547290546, -0.7934336533776436], [2.0683868805796823, -3.052145945958811, -2.4619767966373414]]
from math import sin,pi,tau,tan,atan,remainder,sqrt
import json,random
from pathlib import Path
n=16
def J(r):return n*n*sin(tau*r/(12*n*n))
def C(r):return (2*n*n*sin(pi*r/(12*n*n)))**2
def T(r,rho):return n*atan(rho*J(r)/n)
def wrap(x):return remainder(x,tau)
def invert(r,obs,L,lo,hi):
    # Sweep every discontinuity of wrapped residual. Minimize exactly on each interval.
    left=T(r,lo);right=T(r,hi)
    breaks=[left,right]
    for y,l in zip(obs,L):
        a=int((y+2*l*left-pi)//tau)
        b=int((y+2*l*right-pi)//tau)
        breaks.extend(((j+.5)*tau-y)/(2*l) for j in range(a+1,b+1))
    breaks.sort()
    best=(1e30,0.)
    slope=[2*l for l in L]
    den=sum(q*q for q in slope)
    for a,b in zip(breaks,breaks[1:]):
        mid=(a+b)/2
        v=[wrap(y+q*mid) for y,q in zip(obs,slope)]
        delta=max(a-mid,min(b-mid,-sum(y*q for y,q in zip(v,slope))/den))
        loss=sum((y+q*delta)**2 for y,q in zip(v,slope))
        if loss<best[0]-1e-12:best=loss,mid+delta
    return n*tan(best[1]/n)/J(r)

def test(L,noise,field=False,close=False):
    rng=random.Random(721)
    errors=[];hits=0;fixed=0
    for r in range(1,12):
        for rho in ([.5] if field else [.495,.505] if close else [.22,.495,.505,.84]):
            initial=FIELD[r-1] if field else [wrap(-2*l*T(r,rho)) for l in L]
            for _ in range(25 if noise else 1):
                obs=[wrap(v+rng.gauss(0,noise)) for v in initial]
                line=C(r)+rng.gauss(0,noise)
                rr=min(range(1,12),key=lambda u:abs(C(u)-line))
                fixed+=min(range(1,12),key=lambda u:sum(wrap(y+2*l*T(u,.5))**2 for y,l in zip(obs,L)))==r
                est=invert(rr,obs,L,.35 if field else 0,.65 if field else 1)
                hits+=rr==r and abs(rho-est)<.005
                errors.append(abs(rho-est))
    return dict(L=L,field=field,sigma=noise,total=len(errors),joint=hits,fixed_label=fixed,
                median=sorted(errors)[len(errors)//2],maximum=max(errors))

def main():
    rho=.84
    alias=n*tan((T(11,rho)-pi)/n)/J(11)
    assert 0<alias<1
    errors=[abs(wrap(2*l*(T(11,rho)-T(11,alias)))) for l in (25,27,28,27.5)]
    assert max(errors[:3])<1e-12 and abs(errors[3]-pi)<1e-12
    rows=[test(L,s,f) for L,f in [([25,27,28],True),([25,27,28],False),([25,27,28,27.5],False)]
          for s in (0,.05,.2)]
    assert rows[0]['joint']==11 and rows[6]['joint']==44
    data=dict(alias=alias,phase_distance=errors,rows=rows,min_gap=C(1),
              maxT=T(11,1),max_field_prior_width=T(11,.65)-T(11,.35))
    data['one_percent']=[test([25,27,28,27.5],s,close=True) for s in (0,.05,.2)]
    import cmath
    err=0
    for r in range(12):
        for c in (.22,.495,.505,.84):
            for k in (-1.,0.,1.):
                f=cmath.exp(1j*k/n)
                a=c*J(r)/n
                u=cmath.exp(1j*tau*r/(12*n*n))
                w=1.2+n*n*(2-(1+1j*a)*f-(1-1j*a)*f.conjugate())+n**4*(2-u-u.conjugate())
                pred=1.2+C(r)+4*n*n*sin(k/(2*n))**2+2*c*J(r)*n*sin(k/n)
                err=max(err,abs(w-pred))
    assert err<1e-9
    data['max_stencil_error']=err
    print(data['one_percent'],err)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
