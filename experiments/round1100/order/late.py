import numpy as np,csv
from pathlib import Path
from reader import read
vdir=Path('vectors');old=Path('../../round1092/persistence/stable')
f0={f:float(np.load(f'../../round494/moving/{f}.npz')['w']) for f in ['pure','mixed','weak']}
rows=[]
for p in sorted(vdir.glob('*_motion_*npz')):
 f,m,c,_,h,dt=p.stem.split('_')
 w=np.load(p)['w'][200:]
 amp=np.linalg.norm(w,axis=1)
 u=w/amp[:,None]
 # future records projected onto their own initial direction, triangular matrix
 z=u.conj()@u.T
 y=np.angle(z[:,1:]*z[:,:-1].conj())
 top=np.triu_indices(len(w)-1)
 valid=y[top]
 assert valid.min()>0
 end=np.c_[np.zeros(len(w)),np.cumsum(y,axis=1)]
 phi=end-end.diagonal()[:,None]
 d12=(phi[:,12:]-phi[:,:-12])[np.triu_indices(len(w)-12)]
 assert d12.max()<2*np.pi
 assert np.min(abs(z))>.9
 # continuity from first packet suffices to check omitted intervals even without a reference phase path
 x=np.load(old/p.name)['track'][0][200:]
 tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(x)**2))]
 i,j=np.triu_indices(len(tau),1)
 e=(phi[i,j]/(tau[j]-tau[i])/f0[f]-1)*1.e6
 e2=(phi[i,j]/(tau[j]-tau[i])/f0['pure']-1)*1.e6
 q=j-i
 # Require relative amplitude above 5% over the measurement
 rmin=np.min(amp/np.maximum.accumulate(amp))
 assert rmin>.05
 for a in range(0,567,113):
  t=w[a:a+101];proj=t@t[0].conj()
  # direct online replay on ten-step packets
  assert abs(list(read(proj[::10,None]))[-1][0]-phi[a,a+100])<1e-9
 r=dict(f=f,c=c,h=h,dt=dt,w=f0[f],minamp=rmin,projmin=np.min(abs(z)),mininc=valid.min(),maxinc=valid.max(),max12=d12.max(),min100=1+np.max(q[abs(e)>100],initial=0),min500=1+np.max(q[abs(e)>500],initial=0),all500best=np.min(abs(e[q>=500])),other=float(e2[q==680][0]))
 for d in [100,300,500,680]:
  v=e[q==d];n=np.argmax(abs(v))
  r.update({str(d)+'_'+k:a for k,a in dict(low=v.min(),high=v.max(),worst=v[n],start=200+n,count100=np.sum(abs(v)<=100),count500=np.sum(abs(v)<=500)).items()})
 rows.append(r)
 print(f,c,h,dt,*[round(r[k],2) for k in ['100_worst','300_worst','500_worst','680_worst','min100','min500','all500best','other']])
with open('late.csv','w') as g:
 q=csv.DictWriter(g,fieldnames=rows[0]);q.writeheader();q.writerows(rows)
