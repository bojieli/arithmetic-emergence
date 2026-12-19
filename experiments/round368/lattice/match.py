from analyze import *
def compare(name):
 cfg,a,y,m,A,B=get(name)
 N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 if cfg['exe'] not in ('dressed','local'):return
 base=('q' if seed else 'empty')+str(R)
 if not Path(base+'.json').exists():return
 c,a0,y0,m,A0,B=get(base)
 J=a[:,33]+2*a[:,34];J0=J[0];ref=a0[0,33]+2*a0[0,34]
 m,nom,B=np.fromfile(f'profile{R}.bin',count=3)
 out=dict(name=name,N=N,R=R,dt=dt,T=T,ref=base,jmatch=J0/ref-1,corematch=a[0,39]/a0[0,39]-1,cost=(a[0,11]-a0[0,11])*B/nom,energy=(a[0,11]-m*J0)*B/nom)
 for key,d in [('',a),('ref',a0)]:
  n=d[:,0]/B;j0=d[0,33]+2*d[0,34];early=(n>=1)&(n<=4);fourth=(n>=3)&(n<=4)
  if n[-1]<4:continue
  out[key+'std']=np.std(d[early,39]/j0)
  out[key+'export']=d[fourth,12][-1]/d[0,11]
  out[key+'core']=d[fourth,40].mean()/j0
  out[key+'J']=(d[fourth,33]+2*d[fourth,34]).mean()/j0
 return out
rows=[]
for name in names():
 r=compare(name)
 if r:
  rows.append(r)
  print(name,*['%.6g'%r.get(k,np.nan) for k in ['jmatch','corematch','cost','std','refstd','export','refexport','core','refcore']])
if rows:write(rows,'match.csv')
