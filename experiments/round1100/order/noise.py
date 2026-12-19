import csv,numpy as np
rows=[]
for a in csv.DictReader(open('late.csv')):
 if a['c'] not in 'AB':continue
 f,c,h,dt=[a[k] for k in ('f','c','h','dt')]
 p=f'{f}_motion_{c}_900_{h}_{dt}.npz'
 w=np.load('vectors/'+p)['w'][200:]
 x=np.load('../../round1092/persistence/stable/'+p)['track'][0][200:]
 tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(x)**2))]
 u=w/np.linalg.norm(w,axis=1)[:,None]
 z=u.conj()@u.T
 angle=np.angle(z[:,1:]*z[:,:-1].conj())
 end=np.c_[np.zeros(len(w)),np.cumsum(angle,axis=1)]
 i,j=np.triu_indices(len(w),500)
 dphi=end[i,j]-end[i,i]
 base=float(a['w'])*(tau[j]-tau[i])
 pmin=float(a['projmin'])
 margin=min(2*np.pi-float(a['max12']),float(a['mininc']))
 for d in [500,680]:
  k=(j-i)>=d
  r=dict(f=f,c=c,h=h,dt=dt,d=d)
  for ppm in [100,500]:
   slack=np.min((base*ppm/1e6-abs(dphi-base))[k])
   r['eps'+str(ppm)]=np.sqrt(1+pmin*np.sin(np.clip(slack,0,margin/2)))-1
  for e in [.001,.01]:
   err=np.arcsin((2*e+e**2)/pmin)
   assert 2*err<margin
   assert (pmin-2*e-e**2)/(1+e)**2>.9
   assert float(a['minamp'])*(1-e)/(1+e)>.05
   r[str(e)]=np.max(((abs(dphi-base)+err)/base)[k])*1e6
  rows.append(r)
with open('noise.csv','w') as g:
 q=csv.DictWriter(g,fieldnames=rows[0]);q.writeheader();q.writerows(rows)
for c in 'AB':
 for d in [500,680]:
  sub=[a for a in rows if a['c']==c and a['d']==d]
  print(c,d,*[(k,min(a[k] for a in sub) if k.startswith('eps') else max(a[k] for a in sub)) for k in ('eps100','eps500','0.001','0.01')])
