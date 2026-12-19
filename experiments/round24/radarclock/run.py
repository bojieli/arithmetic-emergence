"""Embedded n=16 field measurements from round23/decode/results.json."""
DATA = {
    25 : ([50.01724273221129, 50.01724273221129], [0.0, -0.5226187037504832, -1.0380784588150573, -1.5402382581181906, -2.020562722474083, -2.471683113126587, -2.889117376707528, 3.0181276767331213, 2.6888419186437162, 2.414945061976337, 2.2060967307812964, 2.0683868805796823]) ,
    27 : ([54.01871414984722, 54.01871414984722], [0.0, -1.5691001186075157, -3.1312831286196645, 1.6054382185699336, 0.08098731073963039, -1.413387953207745, -2.868546329368426, 1.9986097348756, 0.6475673588777848, -0.6517623760608637, -1.8984440547290546, -3.052145945958811]) ,
    28 : ([56.01942397481066, 56.01942397481086], [-2.7333690866271354e-13, -2.092662121275467, 2.1049167128866673, 0.0355275029422355, -2.010470985465569, 2.2577597673815593, 0.2843782161923508, -1.6405790664357873, 2.7649345279965525, 0.9515445685525767, -0.7934336533776436, -2.4619767966373414]) ,
    36 : ([72.0240846307336, 72.0240846307337], [-1.270095140171179e-13, 0.001694511085183148, 0.013544631875978652, 0.04570223400876183, 0.108423318434278, 0.21056932134563877, 0.3626150082077384, 0.5797380432045303, 0.8548683143886668, 1.2297747357421271, 1.6713314994513495, 2.2086240172703278]) ,
}
from pathlib import Path
import random,json
from math import sqrt, sin, tau, atan, remainder
N=16
labels=range(12)
slope=[2*N*atan(.5*N*sin(tau*r/(12*N*N))) for r in labels]
velocity=72/sum(DATA[36][0])
noise=.05*sqrt(2)
def wrap(x):return remainder(x,tau)

def fit(phases,ranges,sigma,offsets):
    # Independent groups or a single adjustable ring. Each offset is relative to group base.
    groups=[]
    for indices, shifts in offsets:
        mean=sum(ranges[i]-s for i,s in zip(indices,shifts))/len(indices)
        center=min(512,max(320,round(N*mean)))
        choices=[]
        left=right=center
        while left>=320 or right<=512:
            if left<320 or (right<=512 and abs(right-N*mean)<abs(left-N*mean)):
                b=right
                right+=1
            else:
                b=left
                left-=1
                if right==center:right+=1
            penalty=len(indices)*((b/N-mean)/sigma)**2
            choices.append((penalty,b/N))
            # Worst possible total phase loss at nearest length bounds improvement.
            if penalty>choices[0][0]+len(indices)*(tau/2/noise)**2:break
        groups.append((indices,shifts,choices))
    plug=[0.]*len(phases)
    for indices,shifts,choices in groups:
        for i,s in zip(indices,shifts):plug[i]=choices[0][1]+s
    def decode(lengths):
        return min(labels,key=lambda r:sum(wrap(p+slope[r]*l)**2 for p,l in zip(phases,lengths)))
    initial=decode(plug)
    best=float('inf')
    for r in [initial]+[k for k in labels if k!=initial]:
        lengths=[0.]*len(phases)
        cost=0
        for indices,shifts,choices in groups:
            local=float('inf')
            for penalty,b in choices:
                if penalty>=local:break
                q=penalty
                for i,s in zip(indices,shifts):
                    q+=(wrap(phases[i]+slope[r]*(b+s))/noise)**2
                if q<local:local,base=q,b
            for i,s in zip(indices,shifts):lengths[i]=base+s
            cost+=local
            if cost>=best:break
        if cost<best:best,pred,final=cost,r,lengths
    return initial,plug,pred,final

def trial(L,adjustable,sigma,bias=0):
    groups=[([i],[0]) for i in range(len(L))]
    if adjustable:groups=[(range(len(L)),[l-L[0] for l in L])]
    rng=random.Random(41055)
    hits=[0]*4
    squared=[0.]*3
    perfect=0
    count=0
    for r in labels:
        for _ in range(100):
            p=[DATA[l][1][r]+rng.gauss(0,noise) for l in L]
            R=[velocity*sum(DATA[l][0])*.5*(1+bias)+rng.gauss(0,sigma) for l in L]
            def decode(lengths):
                return min(labels,key=lambda u:sum(wrap(y+slope[u]*x)**2 for y,x in zip(p,lengths)))
            plug,A,joint,B=fit(p,R,sigma,groups)
            for i,k in enumerate((decode(L),decode(R),plug,joint)):hits[i]+=int(k==r)
            for i,X in enumerate((R,A,B)):squared[i]+=sum((u-v)**2 for u,v in zip(L,X))
            perfect+=joint==r and B==list(L)
            count+=1
    return dict(L=L,adjustable=adjustable,sigma=sigma,bias=bias,total=count,
                hits_known_raw_snapped_joint=hits,exact_joint=perfect,
                rms_raw_snapped_joint=[sqrt(x/count/len(L)) for x in squared])

def differential(error):
    rng=random.Random(41055)
    hits=0
    for r in labels:
        for _ in range(100):
            p=[DATA[l][1][r]+rng.gauss(0,noise) for l in [25,27,28]]
            # Consume same timing draws as the other designs but discard them.
            for _ in range(3):rng.gauss(0,1)
            pred=min(labels,key=lambda u:abs(wrap(p[2]-p[1]+slope[u]*(1+error))))
            hits+=pred==r
    return dict(assumed_shift_error=error,hits=hits,total=1200)
def main():
    rows=[trial(L,a,s,b) for L,a in [([25],False),([25,27,28],False),([25,27,28],True)]
          for s,b in [(.01,0),(.05,0),(.15,0),(.3,0),(.05,.01)]]
    out=dict(min_gap=min(abs(wrap(x-y)) for x in slope for y in slope if x!=y),
             differential=[differential(e) for e in (0,1/16,2/16)],
             calibrated_velocity=velocity,
             residuals=[dict(L=l,nominal=.25*sum(t)-l,calibrated=velocity*sum(t)/2-l) for l,(t,_) in DATA.items()],
             phase_error=max(abs(wrap(p+slope[r]*l)) for l,(_,phases) in DATA.items() for r,p in enumerate(phases)),
             rows=rows)
    assert rows[5]['hits_known_raw_snapped_joint'][0]==1200
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
