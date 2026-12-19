from rate import *
shifts=(0,1,2,-2,-1)
def obs(p,j,k):
 job=(p,220,j,k,2,.1,1100)
 if not Path(name(job)).exists():return np.nan
 r=next(r for r in rates(job,40) if r[8]==0 and r[9]==900)
 return r[20]*1e6
for p in ('ab','cb'):
 rad=np.array([obs(p,j,'rad') for j in shifts]);pair=np.array([obs(p,j,'pair') for j in shifts])
 pred=rad[:,None]+(pair-rad)[None,:]
 Y=np.array([[obs(p,j,'rotate'+str(l)) for l in shifts] for j in shifts])
 assert abs(Y[0,0]-pair[0])<1e-7 or np.isnan(Y[0,0])
 mask=~np.eye(5,dtype=bool)&np.isfinite(Y)
 if not mask.any():continue
 diff=(Y-pred)[mask]
 print(p,'held-out',len(diff),'RMS ppm',np.mean(diff**2)**.5,'max',abs(diff).max(),'relative',np.mean(diff**2)**.5/pair.std())
 print('original',pair,'cut',rad,'predicted',pred.round(4),'observed',Y.round(4),sep='\n',flush=True)
