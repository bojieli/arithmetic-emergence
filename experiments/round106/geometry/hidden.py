from pathlib import Path
import math,json
records={'mom':[],'source':[],'sample':[]}
for l in Path('hidden.txt').read_text().splitlines():
 k,*v=l.split();records[k].append(list(map(float,v)))
f=[v for i,v in records['source']]
ms=records['mom']
s=records['sample']
assert len(ms)==2801 and len(f)==14001 and len(s)==900
def total(f):return f[0]+2*math.fsum(f[1:])
out=dict(norm=math.sqrt(total([v*v for v in f])),weight=total(f),massneg=-total([min(0,v) for v in f]),masspos=total([max(0,v) for v in f]),max_support=max(i for i,x in enumerate(f) if x!=0),peakneg=min(f),peakpos=max(f),gram=max(abs(t-v) for i,a,t,v,m in ms),rebuilt=max(abs(t-m) for i,a,t,v,m in ms),samples=max(abs(t-v) for n,x,z,t,v,c in s),point=max(abs(t-c) for n,x,z,t,v,c in s),point_sensor=max(abs(t-c) for n,x,z,t,v,c in s if x>0),nonzero=max(abs(t) for n,x,z,t,v,c in s if x>0 and z>0))
print(out)
Path('hidden.json').write_text(json.dumps(out,indent=1)+'\n')
