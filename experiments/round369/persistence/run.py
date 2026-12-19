from pathlib import Path
import json,sys
import numpy as np
import importlib.util
spec=importlib.util.spec_from_file_location('primary','../motion/run.py')
primary=importlib.util.module_from_spec(spec);spec.loader.exec_module(primary)
def evaluate(d):
    a,series=primary.inspect(d)
    t=np.array(series['t']);idx=t<=d['T']/2
    a['short']=dict(end=series['W'][sum(idx)-1],rms=series['rms'][sum(idx)-1],core=series['core'][sum(idx)-1],loss=series['loss'][sum(idx)-1])
    for field in ('W','phase','Wenergy','point'):
        u=np.array(series[field]);a['short'][field]=primary.fit(t[idx & (t>=d['T']/4)],u[idx & (t>=d['T']/4)])[0]
    return a
def read(partial):
 rows={}
 ref=json.load(open('../motion/results.json'))
 for d in json.load(open('plan.json')):
    if partial and not Path(d['name']+'.dat').exists():continue
    a=evaluate(d);rows[d['name']]=a
    r=rows[f"{a['group']}_{a['R']}_0"]
    for key in ['late','short','first','all']:
      w=a[key]
      w['phase_ratio']=w['phase']/r[key]['phase']
      w['point_ratio']=w['point']/r[key]['point']
      w['expected']=float(np.sqrt(1-w['W']**2))
      w['residual']=w['phase_ratio']/w['expected']-1
    b=ref[a['name'].replace('closed','base')]
    x=a['short']
    a['changes']=dict(speed=x['W']-b['late']['W'],rate=x['phase_ratio']-b['late']['phase_ratio'],
       core=x['core']-b['core'],end=x['end']-b['end'],width=x['rms']-b['rms'])
    print(a['name'],*[f'{y:.6g}' for y in [a['end'],a['core'],a['width_ratio'],a['loss'],a['balance'],a['damping_margin'],a['late']['W'],a['late']['phase_ratio'],a['late']['expected'],a['late']['residual'],a['changes']['rate']]])
 return rows
if __name__=='__main__':
 partial='--partial' in sys.argv
 z=read(partial)
 if not partial:json.dump(z,open('results.json','w'),indent=1,allow_nan=False)
