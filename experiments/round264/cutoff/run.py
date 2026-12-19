import sys,json,math,cmath
from pathlib import Path
def peak(x):return max(map(abs,x))
def analyze(partial=False):
    rows=json.loads(Path('schedule.json').read_text())
    data={}
    for t in Path('raw.txt').read_text().splitlines():
        v=t.split()
        if len(v)!=8 and partial:continue
        assert len(v)==8
        k=tuple(map(int,v[:3]))
        assert k not in data
        data[k]=list(map(float,v[3:]))
    out=[]
    for r in rows:
        i=r['i'];level=r['level']
        if partial and (i,-1,r['P']) not in data:continue
        v=lambda s,t:data[i,s,t]
        times=[2**j for j in range(r['P'].bit_length())]
        z=dict(i=i,n=r['n'],group=r['group'],physical=r['physical'],delta=r['delta'],times=times,
          calibration=max(abs(m/level-1) for m in v(1,0)[2:]),
          raw=max(abs(v(s,p)[0]/v(s,0)[0]-1) for p in times for s in (1,-1)),
          zero=max(v(s,p)[1]/level for p in times for s in (1,-1)),
          other=max(abs(v(s,p)[0]-math.fsum(v(s,p)[1:]))/level for p in times for s in (1,-1)))
        C=complex(*r['coeff']);d=r['delta']
        pred=[2*(C*cmath.exp(-.5j*d*(p-1))).real*math.sin(p*d/2)/math.sin(d/2)/level for p in times]
        for k,name,frac in zip((0,2,3,4),('total','smooth','high1','high2'),[1.]+r['fractions']):
            measured=[((v(1,p)[k]-v(1,0)[k])-(v(-1,p)[k]-v(-1,0)[k]))/(2*level) for p in times]
            expected=[x*frac for x in pred]
            t=max(range(len(pred)),key=lambda j:abs(expected[j]))
            err=peak(a-b for a,b in zip(measured,expected))
            z[name]=dict(measured=measured,predicted=expected,peak=peak(measured),forecast=peak(expected),
                         error=err,relative=err/peak(expected) if peak(expected) else None,sign=expected[t]*measured[t]>0)
        out.append(z)
    limit=max([1e-10]+[20*r[k]['peak'] for r in out if r['group']=='zero' for k in ('smooth','high1','high2','total')])
    for r in out:
        for k in ('total','smooth','high1','high2'):
            d=r[k]
            d['pass']=d['sign'] and d['relative']<.05 if d['forecast']>limit else None
    return dict(limit=limit,rows=out)
if __name__=='__main__':
    partial='--partial' in sys.argv
    out=analyze(partial)
    print('limit',out['limit'])
    for r in out['rows']:
        print(r['i'],r['group'],r['n'],*[format(t or 0,'.4g') for t in (r['delta'],r['total']['forecast'],r['total']['relative'],
              r['smooth']['forecast'],r['smooth']['relative'],r['raw'],r['zero'],r['other'])],*[r[k]['pass'] for k in ('total','smooth','high1','high2')])
    if not partial:Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
