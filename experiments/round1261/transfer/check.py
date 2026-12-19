from run import *
from scipy.interpolate import PchipInterpolator
from itertools import combinations
import csv
source=(hist/'score.py').read_text().split('rows=[]')[0]
exec(source)
for h in (1,.5):
 for b in (1,-1):
    d={}
    for k in (.8,1,1.2,'21','12'):
        a=np.load(get(k,h,b))['q'];r=np.load(get(k,h,0))['q']
        t=a['t'];T=t+b*delay(t,4)
        if k in ['21','12']:
            print(h,b,k,'retention,drift',min(a['inner']/a['non'][0]),min(a['inner']/a['non']),max(abs(a['total']/a['total'][0]-1)))
        for m in 'ab':
            p,x,*_=signal(a,m,'positive');q,y,*_=signal(r,m,'positive')
            if k in ['21','12']:print(m,min(x,y))
            d[str(k)+m]=PchipInterpolator(q,r['t'])(p)-T
    z=np.array([*d.values(),np.zeros_like(T)])
    # Every pair simultaneously by spread across readings at each eligible secant
    peak=0.;n=0
    for i,j in enumerate(np.searchsorted(T,T+32-1e-10)):
        if j==len(T):break
        n+=len(T)-j
        peak=max(peak,np.max(np.ptp(z[:,j:]-z[:,i,None],axis=0)/(T[j:]-T[i]))*1e6)
    age=np.max(np.ptp(z,axis=0))
    print(h,b,n,peak,age)
    rows=[r for r in csv.DictReader(open('scores.csv')) if float(r['h'])==h and int(r['b'])==b and r['start']=='0']
    assert abs(peak-max(abs(float(r['peak'])) for r in rows))<1e-5
    assert abs(age-max(abs(float(r['age'])) for r in rows))<1e-9
