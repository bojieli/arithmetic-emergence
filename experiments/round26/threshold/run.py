import json,subprocess,tempfile,math
from pathlib import Path
root=Path(__file__).resolve().parent
a=.1
b=1.3
def rate(N,L,k):
    D=(2*N*math.sin(math.pi*k/N)/L)**2
    return math.sqrt(max(0,D*(2*a-D)/(D+2*b-a+math.sqrt((2*b-a)**2+4*b*D))))
def fit(rows,k):
    def f(row):
        return .5*math.log(sum(row[10+j] for j in (k,-k)))
    return sum((row[0]-100)*f(row) for row in rows[60:141])/sum(i*i for i in range(-40,41))
cases=[(3*L,L,12,6,.0001,600) for L in [12,36,42,43,48,60,80]]
cases.extend((180,60,12,mask,.0001,600) for mask in [0,2,4,8,126])
cases.extend((180,60,12,6,e,600) for e in [.001,.00001])
cases.extend([(180,60,24,6,.0001,600),(360,60,24,6,.0001,600)])
cases.extend((3*L,L,12,8,.0001,600) for L in [42,43])
with tempfile.TemporaryDirectory() as t:
    exe=t+'/rotor'
    subprocess.run(['c++','-std=c++17','-O3',str(root/'rotor.cpp'),'-o',exe],check=True)
    lines=iter(subprocess.check_output([exe],input=''.join(' '.join(map(str,row))+'\n' for row in cases),text=True).splitlines())
results=[]
for case in cases:
    N,L,d,mask,e,T=case
    rows=[list(map(float,next(lines).split())) for _ in range(T+1)]
    def summary(row):
        return dict(time=row[0],concentration=row[3],outside=1-row[10],positive3=row[13],pairs=[row[10+k]+row[10-k] for k in range(1,7)])
    D=[summary(row) for row in rows]
    peak=max(D,key=lambda x:x['outside'])
    peak3=max(D,key=lambda x:x['positive3'])
    onset=next((x for x in D if x['outside']>.05),None)
    result=dict(zip(['N','L','steps','mask','epsilon','duration'],case))
    result.update(predicted=[rate(N,L,k) for k in range(1,7)],fits={str(k):fit(rows,k) for k in range(1,7) if mask&(1<<k)},onset=onset,peak=peak,peak3=peak3,
                  early=D[100],final=D[-1],after_peak_min=min(D[int(peak['time']):],key=lambda x:x['outside']),
                  relative_energy_drift=max(abs(row[1]/rows[0][1]-1) for row in rows),
                  relative_charge_drift=max(abs(row[2]/rows[0][2]-1) for row in rows))
    results.append(result)
    print(case,*['%.5g'%x for x in [(onset or {}).get('time',0),(onset or {}).get('positive3',0),peak['outside'],peak['time'],peak3['positive3'],peak3['time'],result['after_peak_min']['outside'],result['relative_energy_drift']]])
assert next(lines,None) is None
assert max(x['relative_energy_drift'] for x in results)<3e-7
assert max(x['relative_charge_drift'] for x in results)<1e-12
assert results[16]['onset'] is None and results[17]['onset']
for i in (5,14,15):
    x=results[i]['onset']
    assert x['pairs'][1]/x['outside']>.98 and x['positive3']/x['outside']<.0001
assert abs(results[10]['fits']['3']-results[10]['predicted'][2])<.00001
(root/'results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
