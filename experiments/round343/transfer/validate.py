from theory import *
from pathlib import Path
beta=(1+(1+.04*m.f(1)[0])**3)/2
keys='mean q otherlow lower upper otherhigh high potential total'.split()
summary=json.load(open('signed.json'))
def diagnostic(x):
    x=dict(x)
    x['adjusted']=x['total']+(beta-1)*x['potential']
    if x['q']:
        x['imbalance']=x['total']/x['q']
        x['adjusted_imbalance']=x['adjusted']/x['q']
    if x['adjusted']:x['gain']=abs(x['total']/x['adjusted'])
    return x
def summarize(rows):
    z={}
    for tag in ('a','b','c'):
        vals=[r for r in rows if (r['row']==0 if tag=='a' else r['row']==1 if tag=='b' else r['row']>1)]
        z[tag]={k:st.mean(r[k] for r in vals) for k in keys}
    z['contrast']={k:z['a'][k]-z['c'][k] for k in keys}
    return {tag:diagnostic(v) for tag,v in z.items()}
forecast={i:summarize(r) for i,r in summary.items()}
if __name__=='__main__':
    print('beta',beta)
    reference=forecast['0']['a']['q']
    data={}
    if Path('results.json').exists():data=json.load(open('results.json'))['summary']
    report={}
    for i,predicted in forecast.items():
        rep={}
        for tag,x in predicted.items():
            u=diagnostic(data[i][tag]) if data else x
            err={k:(u[k]-x[k])/reference for k in keys+['adjusted']}
            rep[tag]=dict(predicted=x,measured=u if data else None,error_over_main_q=err if data else None)
            if tag=='a':
                print(i,*[f'{u[k]:.7g}' for k in ('q','high','total','adjusted')],u.get('gain',''),err['high'],err['total'])
        report[i]=rep
    json.dump(dict(beta=beta,cases=report),open('diagnostics.json' if data else 'predictions.json','w'),indent=1,allow_nan=False)
