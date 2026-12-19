from pathlib import Path
import numpy as np,json,sys
sys.path.insert(0,'../persistence')
from transfer import phases,regressors,V
import run
m=.3594356706798569
def measure(d):
    D=dict(d,R=20,T=246,N=340,m=m,dt=.25)
    x,Y=run.inspect(D);t=np.array(Y['t'])
    a={k:np.array(v) for k,v in Y.items()}
    def fit(i):
        y=t[i]-np.mean(t[i])
        b,c,e=np.polyfit(y,a['W'][i],2)
        r={name:run.fit(y,a[name][i])[0] for name in ('W','phase','demod','point','Wenergy','coreW')}
        return dict(**r,acceleration=float(2*b),center=float(np.mean(t[i])))
    x['windows']=[fit(abs(t-center)<=20) for center in range(143,224,10)]
    x['checks']=[fit((t>=123)&(t<=184)),fit(t>=185),fit(t>=123)]
    x['delta_v']=x['checks'][1]['W']-x['checks'][0]['W']
    x['localdev']=float(np.mean([(z['W']-x['late']['W'])**2 for z in x['windows']])**.5)
    if d['j']==2:x['metrics']=phases(D)
    return x
def augment(x,r):
    def calc(a,b):
        for key in ('phase','demod','point'):a[key+'_ratio']=a[key]/b[key]
        a['expected']=(1-a['W']**2)**.5
        a['residual']=a['phase_ratio']-a['expected']
    for group in ('windows','checks'):
        for a,b in zip(x[group],r[group]):calc(a,b)
    calc(x['late'],r['late'])
def analyze():
    v=json.load(open('pilot_plan.json'))+json.load(open('confirm_plan.json'))
    records={d['name']:measure(d) for d in v}
    estimators=regressors()
    results={}
    for d in records.values():
        if d['index']==0:continue
        rest=records[d['group']+'_0_0'];augment(d,rest)
        if d['j']!=2:continue
        den=next(r['metrics'] for r in V['rows'] if r['group']==d['group'] and r['R']==20 and r['k']==0)
        d['predicted']={k:f(d['metrics'])/f(den) for k,f in estimators.items()}
        d['rest_check']=den['freq']/rest['late']['point']-1
        d['miss']=d['late']['W']-d['target']
        d['passed']=abs(d['miss'])<.0005
        print(d['name'],'k',d['k'],'speed, miss',d['late']['W'],d['miss'],'phase, point, demod',*[d['late'][key+'_ratio'] for key in ('phase','point','demod')])
        print('core, width, acceleration, delta-v, speed rms',d['core'],d['width_ratio'],d['checks'][2]['acceleration'],d['delta_v'],d['localdev'])
    for speed in [14,18]:
        z=[d for d in records.values() if d['index']==speed and d['j']==2]
        series={}
        for key in ('phase','point','demod'):
            vals=[x['late'][key+'_ratio'] for x in z];series[key]=max(vals)-min(vals)
        pairs=[]
        for i,a in enumerate(z):
            for b in z[i+1:]:
                for x in a['windows']:
                    for y in b['windows']:
                        if abs(x['W']-y['W'])<=.002:
                            pairs.append(dict(groups=[a['group'],b['group']],times=[x['center'],y['center']],speeds=[x['W'],y['W']],
                                 d_phase=x['phase_ratio']-y['phase_ratio'],d_point=x['point_ratio']-y['point_ratio'],
                                 acceleration=[x['acceleration'],y['acceleration']]))
        results[speed]=dict(spreads=series,pairs=pairs)
        print(speed,'spread',series,'pairs',len(pairs))
    return dict(records=records,comparisons=results)
if __name__=='__main__':
    d=analyze()
    json.dump(d,open('results.json','w'),indent=1,allow_nan=False)
