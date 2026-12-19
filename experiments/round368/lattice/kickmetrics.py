from analyze import *
def measure(name):
 cfg,a,y,m,A,B=get(name)
 N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 if cfg['exe']!='chirp':return
 base='freeout0R' if lin else 'out0R'
 baseline=base+str(R)
 if not Path(baseline+'.json').exists():return
 a0=get(baseline)[1]
 J=a[:,33]+2*a[:,34];J0=J[0];ref=a0[0,33]+2*a0[0,34]
 r=R/4.63519
 m,nom,B=np.fromfile(f'profile{R}.bin',count=3)
 out=dict(name=name,N=N,R=R,dt=dt,T=T,linear=lin,chi=amp,jmatch=J0/ref-1,corematch=a[0,39]/a0[0,39]-1,energy=(a[0,11]-m*J0)*B/nom,cost=(a[0,11]-a0[0,11])*B/nom,forecast=amp**2/(4.63519**2*.108513)if amp!=99 else np.nan)
 out['error']=max(abs(y['energy_err']))
 n=y['tn'];b=(n>=.2)&(n<=.5)
 if not b.any():return
 out['early']=a[b,39].mean()/J0
 out['earlyr']=y['rms'][b].mean()
 out['J2min']=a[:,40].min()/J0
 for t0,t1 in [(0,1),(3,4),(7,10),(15,20),(40,50),(50,100)]:
  idx=(n>=t0)&(n<=t1)
  if t1>n[-1] or not idx.any():continue
  for key,v in [('J',J/J0),('J1',a[:,39]/J0),('J2',a[:,40]/J0),('V2',a[:,38]/(a[0,31]+2*a[0,32])),('S',y['s']),('E',a[:,11]/a[0,11]),('neutral',a[:,58]*B/nom),('one',a[:,59]*B/nom),('two',a[:,60]*B/nom),('export',a[:,12]*B/nom),('Erest',(a[:,11]-m*J)*B/nom)]:
   out[key+str(t1)+'B']=v[idx].mean()
 return out
rows=[]
for name in names():
 r=measure(name)
 if r:
  rows.append(r)
  print(name,*['%.6g'%r.get(k,np.nan) for k in ['jmatch','cost','forecast','early','J24B','J210B','neutral10B','one10B','two10B','error']])
if rows:write(rows,'kicks.csv')
