from pathlib import Path
from decimal import Decimal as D
from itertools import product
import json,sys
times=list(range(16,129,16))
signs=list(product((1,-1,0),(1,-1)))
peak=lambda a:max(map(abs,a))
def load(f,n):
 m={}
 for row in Path(f).read_text().splitlines():
    a=row.split()
    k=tuple(map(int,a[:n]))
    assert k not in m
    m[k]=[D(v) for v in a[n:]]
    assert all(x.is_finite() for x in m[k])
 return m
def forecast():
    m=load('forecast.txt',2)
    assert len(m)==81 and all(len(x)==54 for x in m.values())
    rows=json.loads(Path('schedule.json').read_text())
    for r in rows:
        j=r['i']//2*2
        for h,k in enumerate(('free','centered','corrected')):
            r[k]=[float(D(str(r['eps']))**3*sum(m[j,t][p]-m[j,0][p] for p in range(h+1))) for t in times]
    diagnostics=[]
    for i in (2,8,14):
        v=[abs(float(m[i,t][j]-m[i+2,t][j])) for t in [0]+times for j in range(4,53)]
        center=max(abs(float(m[i,t][4]-m[i+2,t][4])) for t in [0]+times)
        isolated=max(float(abs(m[i,t][3]/m[i+2,t][3]-1)) for t in [0]+times)
        off=max(abs(float(m[i,t][-1]-m[i+2,t][-1])) for t in [0]+times)
        assert max(v)<1e-10 and isolated<1e-10 and off>.01
        diagnostics.append(dict(i=i,line=max(v),center=center,isolated=isolated,offaxis=off))
    return dict(rows=rows,checks=diagnostics)
def evaluate():
    results=json.loads(Path('predictions.json').read_text())
    m=load('raw.txt',4)
    assert len(m)==18*54
    predictions=results['rows']
    for r in predictions:
        i=r['i']
        initial=m[i,1,1,0][0]
        r['initial']=float(initial)
        for h,k in enumerate(('free','centered','corrected')):
            def value(t):
                return float(sum((1 if a else -2)*b*sum(m[i,a,b,t][j]-m[i,a,b,0][j] for j in range(h+1)) for a,b in signs)/4)
            r[k+'_measured']=[value(t) for t in times]
    comparisons=[]
    for j in (0,1):
      for label in ('corrected','free'):
        diff=lambda x,y:[a-b for a,b in zip(x,y)]
        signal=lambda i,k:diff(predictions[i+2+j][k],predictions[i+4+j][k])
        y=signal(0,label);m0=signal(0,label+'_measured');m1=signal(6,label+'_measured')
        m2=signal(12,label+'_measured')
        ref=peak(predictions[j][label])
        ref2=peak(predictions[12+j][label])
        h=max(range(8),key=lambda i:abs(y[i]))
        obs=peak(m0)/ref;err=peak(diff(m0,y))/ref
        sign=m0[h]*y[h]>0
        swapped=peak(a+b for a,b in zip(m0,m1))/ref
        null=peak(m2)/ref2
        comparisons.append(dict(j=j,eps=predictions[j]['eps'],label=label,ref=ref,refnull=ref2,
          contrast=m0,expected=y,swap=m1,equal=m2,peak=obs,forecast=peak(y)/ref,
          signed=m0[h]/ref,time=times[h],err=err,swaperror=swapped,null=null,sign=sign,
          relative=peak(m0)/predictions[2+j]['initial'],
          passed=obs>.001 and obs>10*err and err<.001 and sign and swapped<.001 and null<.001))
    results['comparisons']=comparisons
    return results
if __name__=='__main__':
    if '--predict' in sys.argv:
        z=forecast()
        print(z['checks'])
        path='predictions.json'
    else:
        z=evaluate()
        for x in z['comparisons']:
            print(x['label'],x['eps'],x['passed'],*[format(x[k],'.6g') for k in ('peak','signed','err','null','swaperror','relative')])
        path='results.json'
    Path(path).write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
