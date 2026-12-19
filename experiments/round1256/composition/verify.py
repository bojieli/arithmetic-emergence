from run import *
import csv
from scipy.interpolate import PchipInterpolator
for k in ['21','12']:
 rows=list(csv.DictReader(open(k+'/scores.csv')))
 for h in [1,.5]:
    for b in [1,-1]:
        out=np.load(path(k,h,360,b,3072))['q'];ref=np.load(path(k,h,0,0,3104))['q']
        t=out['t'];tau=t+b*delay(t,360)
        y=[]
        for a,m in zip('ab',[.4156269377774534,.3594356706798569]):
            def ph(arr):
                z=arr[a+'r']+arr['d'+a+'i']/m+1j*(arr[a+'i']-arr['d'+a+'r']/m)
                return np.unwrap(np.angle(z/z[0]))
            y.append(PchipInterpolator(ph(ref),ref['t'])(ph(out))-tau)
        y.append(y[1]-y[0])
        for idx,e in enumerate(y):
            starts=np.arange(len(t)-63)
            end=np.searchsorted(tau,tau[starts]+32-1e-10)
            peak=0;first=len(t);fcount=0
            for i,j in zip(starts,end):
                if j>=len(t):continue
                v=abs((e[j:]-e[i])/(tau[j:]-tau[i]))*1e6
                peak=max(peak,v.max())
                fails=np.flatnonzero(v>500)
                fcount+=len(fails)
                if len(fails):first=min(first,j+fails[0])
            val,=[r for r in rows if float(r['h'])==h and r['lag']=='360' and r['method']=='positive' and r['sign']==('pos' if b==1 else 'neg') and r['start']=='0' and int(r['mode'])==idx]
            assert abs(abs(float(val['peak']))-peak)<1e-4
            print(k,h,b,idx,round(peak,5),fcount,t[first] if first<len(t) else '-')
