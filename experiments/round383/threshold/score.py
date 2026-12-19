from pathlib import Path
import numpy as np,json
def first(x):
 return np.flatnonzero(x)[0] if x.any() else -1
def info(x):
 return ' '.join(f'{k}={v:.7g}' for k,v in x.items())
rows={}
for p in Path('data').glob('*.json'):
 j=json.loads(p.read_text())
 args=j['args']
 n,R,dt,T,stride,bc,lin,a,seed,damp,width,limit,k,ratio=args[:14]
 assert [n,R,T,stride,bc,lin,damp,width,k,ratio]==[540,20,420,1,1,0,.5,25,0,1]
 assert np.isclose(seed,a*a)
 c=args[14] if len(args)>14 else 0
 r=int(p.name[1])
 d=np.loadtxt(p.with_suffix('.dat'))
 assert d.shape==(421,82) and np.isfinite(d).all() and np.array_equal(d[:,0],np.arange(421))
 S=d[:,16]; A=d[:,31]; F=d[:,1]; E=d[:,11]; Q=d[:,33]; U=d[:,34]
 assert np.allclose(d[:,3],Q) and np.allclose(d[:,45],S)
 x=d[:,60]/A
 rms=np.sqrt(d[:,5]/F)
 assert abs(x).max()<1
 # R and 2R, fixed center. Also record centroid-following 2R.
 E1=d[:,21]/E[0];E2=d[:,30]/E[0]
 out=dict(tQminus=first(d[:,27]>0),Nminus=d[:,27].max(),tQplus=first(d[:,28]>0),tSminus=first(S<=-1),minS=S.min(),timeS=S.argmin(),absS=max(abs(S)),maxYabs=max(abs(d[:,75])),avgSmin=d[:,13].min()/n**3)
 out.update(E0=E[0],balance=max(abs((E+d[:,12])/E[0]-1)),lost=d[-1,12]/E[0],E1init=E1[0],E1max=E1.max(),tE1max=E1.argmax(),E1end=E1[-1],E2end=E2[-1],E2moving=d[-1,68]/E[0],minE2=E2.min())
 out.update(minWidth=min(rms/rms[0]),tminWidth=rms.argmin(),peakA=max(A/A[0]),tpeakA=A.argmax(),peakF=max(F/F[0]),endA=A[-1]/A[0],endF=F[-1]/F[0],coreA=d[-1,66]/A[0],coreF=d[-1,7]/F[0],coreQ=d[-1,9]/Q[0],peakB=max(d[:,32])/A[0],driftQ=max(abs(Q/Q[0]-1)),driftW=max(abs((Q+2*U)/(Q[0]+2*U[0])-1)),maxGap=max(abs(A/A[0]-Q/Q[0])))
 rows[(r,a,c,dt)]=out
for key,row in sorted(rows.items()):
 print(*key,info(row))
