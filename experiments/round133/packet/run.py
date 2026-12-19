from acquire import *
from prepare import speed
from math import isfinite,atan2
from itertools import accumulate
import statistics
g=gamma*E3/E2
def span(v):return [min(v),max(v)]
def diff(a,b):return [u-v for u,v in zip(a,b)]
def slope(x):
    c=(len(x)-1)*.5
    return sum((i-c)*v for i,v in enumerate(x))/(.8*sum((i-c)**2 for i in range(len(x))))
def bend(x):
    t=(len(x)-1)//4+1
    return slope(x[-t:])-slope(x[:t])
def integ(x):return .8*(sum(x)-.5*(x[0]+x[-1]))
def odd(a,b):return [v*.5 for v in diff(a,b)]
def theta(x):
    return list(accumulate([-cmath.phase(t*y.conjugate()) for y,t in zip(x,x[1:])],initial=-cmath.phase(x[0])))
def read_one(rows,c,z):
    j=4+12*(z['r']-1)
    a=list(zip(*(q[j:j+12] for q in rows)))
    k=tau/120
    u=[complex(t,y) for t,y in zip(a[6],a[7])]
    F=[];G=[]
    for w,co,si in zip(a[0],a[1],a[2]):
        F.append(c['phi']*(co+c['reflection']*si)/w)
        G.append(k*c['phi']*(c['reflection']*co-si)/w)
    def center(j,size):
        return [atan2(y,x)*size/tau for y,x in zip(a[j+1],a[j])]
    return dict(action=a[0],X=center(1,120),W=center(3,160),powerX=center(10,120),momentum=[v/a[0][0] for v in a[5]],signal=u,bound=rows[0][2],residual=rows[0][3],F=F,G=G,mean=[x/y for x,y in zip(a[8],a[0])])
def observations(c,z,rows,b):
    t=c['T']+1
    ref,pos,neg=sets=[read_one(rows[j*t:(j+1)*t],c,z) for j in range(3)]
    def ratio(y):return [-cmath.phase(i/j) for i,j in zip(y['signal'],ref['signal'])]
    ph=odd(ratio(pos),ratio(neg))
    tr={k:odd(pos[k],neg[k]) for k in ['X','powerX','W','momentum','mean']}
    tr['phase']=ph
    pv=theta(ref['signal']);nu=slope(pv);omega=z['omega']
    I,G=integ(ref['F']),integ(ref['G'])
    clock=-ph[-1]/(nu*I);imp=tr['momentum'][-1]/(omega*G)
    R=z['full' if b else 'ratio']
    s=1-c['beta']**2
    obs=dict(clock=clock,impulse=imp)
    preds=dict(mono=dict(clock=R*omega/nu,impulse=R),blend=dict(clock=g,impulse=g*s),full=dict(clock=g/s,impulse=g))
    errors={k:{j:abs(q[j]/obs[j]-1) for j in obs} for k,q in preds.items()}
    errors['limit']=errors['full' if b else 'blend']
    errors['rival']=errors['blend' if b else 'full']
    phase_max=max(abs(v) for y in [pos,neg] for v in ratio(y));signal=min(abs(v/d['signal'][0]) for d in sets for v in d['signal'])
    bound=max(d['bound'] for d in sets)
    checks=dict(peak=bound,physical_peak=bound/c['n'],residual=max(d['residual'] for d in sets),phase=phase_max,min_signal=signal,
        readout=signal>=.1 and phase_max<.2,weak=bound<.1,action=max(abs(v/d['action'][0]-1) for d in sets for v in d['action']),speed_gap=abs(slope(ref['W'])-c['v']),unforced_x=max(map(abs,ref['X'])),signed_center_speed_change=slope(tr['W']))
    return dict(r=z['r'],obs=obs,preds=preds,errors=errors,checks=checks,phase=ph[-1],deltaP=tr['momentum'][-1],x=tr['X'][-1],bend=bend(tr['X']),power_bend=bend(tr['powerX']),speed=slope(ref['W']),nu=nu,omega=omega,carrier_rate=omega-z['q']*c['v'],I=I,G=G,traces=tr,vacuum=dict(F=ref['F'],G=ref['G'],W=ref['W'],phase=pv))
def score_one(c,b):
    raw=Path('raw%d_%d.txt'%(c['index'],b))
    rows=[list(map(float,t.split())) for t in raw.read_text().splitlines()]
    N=c['T']+1
    assert len(rows)==3*N
    assert all(len(u)==28 and u[0]==10*c['index']+b*3+i//N and u[1]==i%N and all(map(isfinite,u)) for i,u in enumerate(rows))
    comp=[observations(c,z,rows,b) for z in c['modes']]
    return dict(index=c['index'],n=c['n'],beta=c['beta'],group=c['group'],law='full' if b else 'blend',components=comp,gap=abs(comp[0]['speed']-comp[1]['speed']))
def summarize(rows):
    a=[x for r in rows for x in r['components']]
    v=dict(n=len(a),speed_pair=max(t['gap'] for t in rows))
    v.update({k:span([x[k] for x in a]) for k in ['phase','deltaP','bend','power_bend','speed','nu']})
    v['checks']={k:span([x['checks'][k] for x in a]) for k in a[0]['checks']}
    for k in ['clock','impulse']:
        v[k]=dict(span=span([x['obs'][k] for x in a]),sign=sum(x['obs'][k]>0 for x in a))
        for p in ['mono','limit','rival']:
            y=[x['errors'][p][k] for x in a]
            v[k][p]=dict(median=statistics.median(y),maximum=max(y),passes=sum(z<=(.15 if p=='mono' else .1) for z in y))
    return v
def evaluate(partial):
    verify('protocol');verify('upstream')
    rows=[]
    for c in schedule():
        for b in (0,1):
            try:r=score_one(c,b)
            except FileNotFoundError:
                if partial:continue
                raise
            rows.append(r)
    res=dict(rows=rows,g=g)
    for law in ['blend','full']:
        d=[r for r in rows if r['law']==law]
        groups={key:[r for r in d if r['group']==key] for key in ['primary','fine']}
        groups['controls']=[r for r in d if r['group'] not in ('primary','fine')]
        groups.update({str(n):[r for r in groups['primary'] if r['n']==n] for n in [2,4,8]})
        res[law]={k:summarize(v) for k,v in groups.items() if v}
    return res
if __name__=='__main__':
    partial='--partial' in sys.argv
    data=evaluate(partial)
    for r in data['rows']:
        print(r['index'],r['law'],r['n'],r['beta'],*[tuple(round(v,6) for v in (x['obs']['clock']/g,x['obs']['impulse']/g,x['checks']['speed_gap'],x['checks']['peak'])) for x in r['components']])
    if not partial:
        assert len(data['rows'])==40
        Path('results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
