import numpy as np,json
from pathlib import Path
from scipy.optimize import brentq
import sys
group={'light':.8,'control':1.,'heavy':1.2}
def args(g,index,j,k):
    a=group[g];tag=f'{g}_{index}_{j}';v=[340,20,.25,246,1,1,0,a,a*a,.5,25.,0,k,1.]
    return dict(name=tag,group=g,index=index,j=j,k=k,target=index/100,args=v)
def speed(f):
    v=np.loadtxt(f,usecols=[0,31,60])
    i=v[:,0]>=123
    return float(np.polyfit(v[i,0],v[i,2]/v[i,1],1)[0])
def pilot():
    v={}
    for g in group:
        z=[]
        for x in [0,10,15]:
            p=Path('../diagnostic')/f'{g}_20_{x}.dat'
            z.append(speed(p))
        v[g]=z
    json.dump(v,open('pilot.json','w'),indent=1)
def prepare():
    v=json.load(open('pilot.json'))
    for g,y in v.items():
        a,b=np.linalg.solve([[.1,.1**3],[.15,.15**3]],np.array(y[1:])-y[0])
        yield args(g,0,0,0.)
        for index in (14,18):
            k=brentq(lambda x:y[0]+a*x+b*x**3-index/100,0,.16)
            for j in (-1,0,1):yield args(g,index,j,k+.007*j)
def confirm():
    jobs=json.load(open('pilot_plan.json'))
    for g in group:
        for index in (14,18):
            z=[x for x in jobs if x['index']==index and x['group']==g]
            v=[speed(x['name']+'.dat') for x in z];k=[x['k'] for x in z]
            print(g,index,v)
            assert v[0]<index/100<v[2] and v[0]<v[1]<v[2]
            fit=np.polyfit(k,v,2)
            p=brentq(lambda x:np.polyval(fit,x)-index/100,k[0],k[2])
            yield args(g,index,2,p)
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='extract':pilot()
    else:
        v=list(prepare() if cmd=='pilot' else confirm())
        json.dump(v,open(cmd+'_plan.json','w'),indent=1)
        with open(cmd+'_jobs.txt','w') as file:
            for d in v:print(d['name'],*d['args'],file=file)
