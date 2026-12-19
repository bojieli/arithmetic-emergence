import numpy as np, json,sys
from pathlib import Path
sys.path.insert(0,'../diagnostic')
from diagnose import phases
V=json.loads(Path('../diagnostic/results.json').read_text());fields=V['fit']['fields']
train=[x for x in V['rows'] if x['R']==16 and x['k']==0 and x['group']!='free']
def fit(fields):
    X=lambda u:np.array([u[key] for key in fields])
    U=np.array([X(a['metrics']) for a in train]);mu=U.mean(axis=0);s=U.std(axis=0);U=(U-mu)/s
    y=np.array([a['metrics']['freq']-a['metrics']['scalar'] for a in train])
    b=np.linalg.solve(U.T@U+.1*np.eye(len(fields)),U.T@(y-y.mean()))
    return lambda u:float(u['scalar']+y.mean()+((X(u)-mu)/s)@b)
def regressors():
    return dict(full=fit(fields),noscalar=fit(fields[1:]),nobreath=fit(fields[:4]+['width']),nocurv=fit([f for f in fields if f!='curv']))
if __name__=='__main__':
    models=regressors();out={}
    for d in json.load(open('plan.json')):
        x=phases(d)
        for k,f in models.items():x[k]=f(x)
        out[d['name']]=x
        r=out[d['group']+'_'+str(d['R'])+'_0']
        y={k:x[k]/r[k] for k in ['freq','direct','scalar','shape',*models]}
        y['speed']=np.sqrt(1-x['v']**2);x['ratios']=y
        print(d['name'],*[format(q,'.6f') for q in y.values()])
    for tag in ('base','closed','free','nonlinear'):
        z=[x['ratios'] for k,x in out.items() if not k.endswith('_0') and (k.startswith(tag) or tag=='nonlinear' and not k.startswith('free'))]
        print(tag,{k:float(np.median([abs(a['freq']-a[k]) for a in z])) for k in z[0] if k!='freq'})
    json.dump(out,open('transfer.json','w'),indent=1)
