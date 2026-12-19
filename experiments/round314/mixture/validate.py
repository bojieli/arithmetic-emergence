from calc import *
s=json.loads(Path('solutions.json').read_text())
u=np.linspace(1/80**2,1/36**2,1025)
def curve(tag):
 B,P=eig(tag,np.array([0]),np.array([0]),1,1)
 # Group at 12 decimal places for the full grid check. Witnesses use unmerged modes.
 k=np.arange(-6,7);w=np.array([math.comb(12,6+x)/4096 for x in k])
 I=np.indices((13,13,13))-6
 m=np.bincount((I*I).sum(axis=0).ravel(),weights=(w[:,None,None]*w[:,None]*w).ravel())
 M=alpha*(1+K0)*np.pi**2*np.arange(len(m))[m>0]
 L,idx=np.unique(B.ravel().round(12),return_inverse=True)
 q=np.bincount(idx,weights=P.ravel())
 f=np.sqrt(alpha*K0*L[:,None]+M*u[:,None,None]).reshape(len(u),-1)
 return np.array([np.cos(t*f)@(q[:,None]*m[m>0]).ravel() for t in times]).T
ref=r['ref'];p=curve(ref)
rows={}
for tag,item in s['rows'].items():
 n=curve(tag)
 w=np.array(item['w']);assert np.abs(w).sum()<1+1.e-7
 gap=min((p@w).min(),(-n@w).min())
 assert abs(gap-item['gap'])<1e-7 and n[:,0].max()<=s['first']+1e-7
 rows[tag]=float(gap)
witnesses={}
for kk,q in s['ranks'].items():
 m=int(kk)
 def combine(tag,weights):
  vec=np.zeros(m)
  for i,z in weights.items():
   R=1/math.sqrt(u[int(i)])
   v=calc(tag,R,0,tt=times[:m])
   vec+=z*np.array(list(v.values()))
  return vec
 for label in ('equal','witness'):
  if not q[label]:continue
  a=q[label]
  vp=combine(ref,a['positive']);vn=combine(q['tag'],a['negative'])
  err=float(np.max(np.abs(vp-a['gain']*vn)))
  print(kk,label,err)
  assert err<1.e-8
  witnesses[f'{kk}/{label}']=dict(error=err,positive=vp.tolist(),negative=vn.tolist())
Path('checks.json').write_text(json.dumps(dict(gaps=rows,overlaps=witnesses),indent=1))
