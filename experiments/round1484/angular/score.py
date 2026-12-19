import numpy as np,csv,hashlib
from pathlib import Path
root=Path('../../round1377/shape')
refs={(float(r['beta']),float(r['e']),int(r['mode']),int(r['L']),float(r['h'])):r for r in csv.DictReader((root/'summary.csv').open())}
hashes={line.split()[1]:line.split()[0] for line in (root/'raw.sha256').read_text().splitlines()}
mass=np.array([.4156269377774534,.3594356706798569])
peak=lambda v:float(abs(v).max())
def metrics(age):
 rates=(age[2400:]-age[:-2400])/1200-1
 spatial=peak(rates[:,1]-rates[:,2])
 return max(peak(rates),peak(rates[:,:,0]-rates[:,:,1]),spatial),spatial
rows=[];checks=[];gaps={}
for name,digest in sorted(hashes.items()):
 f=root/name
 assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 L,h,dt,e,mode,seed,pct=map(float,f.stem.split('_'))
 key=pct/100,e,mode,L,h
 r=refs[key]
 assert key not in gaps and float(r['dt'])==dt
 b=np.fromfile(f,dtype='<f8').reshape(9601,29)[:,5:].reshape(-1,3,8)
 z=b[:,:,0:4:2]+1j*b[:,:,1:4:2]-1j*(b[:,:,4:8:2]+1j*b[:,:,5:8:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 freq=(p[2400]-p[0])/1200
 common=freq.copy()
 common[1:]=(freq[1]+2*freq[2])/3
 q=p[2400:]-p[2400]
 local=q/freq
 shared=q/common
 gap=local[:,1]-local[:,2]
 g=shared[:,1]-shared[:,2]
 bias=q[:,1]*(1/freq[1]-1/common[1])-q[:,2]*(1/freq[2]-1/common[2])
 gaps[key]=g
 checks.extend([peak(gap-g-bias),*[abs(v-float(r[k])) for v,k in zip([peak(gap),*metrics(local)],['agegap','worst','spatial'])]])
 w,sp=metrics(shared)
 physical=r['readable']=='True' and float(r['charge'])<.001 and float(r['retention'])>=.5 and float(r['energy'])<=1e-5
 row=dict(beta=pct/100,e=e,mode=int(mode),L=int(L),h=h,local=peak(gap),shared=peak(g),late=peak(g[2400:]-g[2400]),worst=w,spatial=sp,passed=physical and w<=.0005)
 for k,v in [('local',gap),('shared',g),('bias',bias)]:
  for j in range(2):
   row[k+str(j)]=peak(v[:,j])
   row[k+str(j)+'Final']=v[-1,j]
 rows.append(row)
assert len(rows)==len(refs) and max(checks)<1e-8
print(len(rows),'of 24 batches',len(checks),'checks',max(checks))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for r in rows:
 if r['e']:print(*[round(r[k],7) for k in ['beta','e','mode','L','h','local','shared','late','worst','spatial']],r['passed'])
for (b,e,m,L,h),g in sorted(gaps.items()):
 if e==.15 and not m and (b,-e,m,L,h) in gaps:
  u=gaps[b,-e,m,L,h]
  print('odd/even',b,L,h,peak((g-u)/2),peak((g+u)/2))
