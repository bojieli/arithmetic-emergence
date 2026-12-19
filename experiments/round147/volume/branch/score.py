from simulate import *
from analysis import timing,paths,pathinfo,read
from cmath import phase
from math import isclose
def fetch(d,k,pos):
    n=name(d,k,pos);c=cfg(d,k)
    if d==2 and not pos:c=dict(c,T=60)
    data=read(c,n,True)[0]
    if d in (2,8):
        ball=json.loads(Path(n+'.ball').read_text())
        for q,v in ball.items():data[round(30/c['cadence'])]['paths'][q].update(v)
    return c,data
def initial(c,rest,moving,path):
    ph,age,y=pathinfo(c,moving,path,1)
    ref=pathinfo(c,rest,path,1)[0]
    return dict(position=y['start'],velocity=y['mean_velocity'],age_rate=ph[1]/ref[1],ratio=(1-ph[1]/ref[1])/(1-age[1]/c['cadence']))
def score():
    scores={}
    for d in (2,8,16,32,64,128):
        for pos in (False,True):
            c,rest=fetch(d,0.,pos)
            for k in ((.125,.10,.15,.20) if d in (2,8) else (.125,)):
                c,b=fetch(d,k,pos)
                row=dict(k=k,d=d,positive=pos,results={},total_intensity=b[0]['I'],total_charge=b[0]['Q'],
                     intensity_drift=max(abs(x['I']/b[0]['I']-1)for x in b),charge_drift=max(abs(x['Q']/b[0]['Q']-1)for x in b))
                for path in paths:
                    v={} if path=='axis' else {'first':initial(c,rest,b,path)}
                    if d in (2,8):
                        v.update(timing(c,rest,b,path))
                        if path=='projected':
                            print(d,pos,k,v['first']['ratio'],v['samples'][-1]['ratio'],v['floor'],v['delay_summary']['ratio_pass'],v['path']['relative'],v['passes'])
                    row['results'][path]=v
                scores[name(d,k,pos)]=row
    Path('results.json').write_text(json.dumps(scores,indent=1)+'\n')
    return scores
if __name__=='__main__':score()
