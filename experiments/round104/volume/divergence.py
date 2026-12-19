from pathlib import Path
import json,math
src=Path('../../round103/periodic')
def entries(f):
 a=[list(map(float,l.split())) for l in f.read_text().splitlines() if l.split()[0].isdigit()]
 return dict(core=[v[25]/a[0][24] for v in a],signal=[math.hypot(v[4],v[5])/math.hypot(a[0][4],a[0][5]) for v in a],second=[(v[16]-v[20])/a[0][16] for v in a])
def compare(a,b):
 d=[abs(x-y) for x,y in zip(a,b)]
 starts={str(e):next((round(1.6*j,2) for j in range(len(d)-31) if min(d[j:j+32])>e),None) for e in (.001,.01,.05)}
 return dict(sustained=starts,quarters=[max(d[:j+1]) for j in [452,904,1356,1808]])
r=entries(src/'packet5.txt')
out={}
for i in range(3):
 f=Path(f'packet{i}.txt')
 if not f.exists():continue
 z=entries(f)
 out[i]={k:compare(r[k],z[k]) for k in r}
 print(i,out[i])
Path('divergence.json').write_text(json.dumps(out,indent=2)+'\n')
