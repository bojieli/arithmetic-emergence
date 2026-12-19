from analyze import phase,t,save,scan,PchipInterpolator,np,sys
from pathlib import Path
from scan import nesting
def read(grid,tag):
 d=np.load('readings/'+grid+tag+'.npz')
 f='1147/wide' if tag=='wide' else '1138/spatial'
 if grid=='base':f='1132/speed' if tag=='wide' else '1128/width'
 if grid=='fine':f='1140/wide'
 if grid=='middle':f='1148/space'
 if grid=='midtime':f='1161/wide' if tag=='wide' else '1161/pair'
 if grid=='both':f='1152/axial' if tag=='axial' else '1150/wide'
 root=Path('../../round'+f+'/compact')
 expected=np.load(root/(tag+'-modes.npz'))['nominal']
 nom=expected[:,5]+1j*expected[:,6]
 cent=np.load(root/(tag+'-centroid.npz'))['center']
 assert max(abs(nom-d['nominalq']))<1e-11
 assert max(abs(cent-d['direct']))<1e-9
 q=d['causalq'][:-14];x=d['causal'][:-14]
 p=phase(q)
 b=np.r_[0,np.cumsum(np.angle(q[:-1]/q[1:]))]
 assert max(abs(p-b))<1e-8
 T=np.r_[0,np.sqrt(1.-np.diff(x)**2).cumsum()]
 amp=min(abs(q[2000:]))/abs(q[0]);lo=min(np.diff(p));hi=max(np.diff(p));speed=max(abs(np.diff(x)))
 assert amp>=.05 and 0<lo<hi<np.pi and speed<=.650000001
 assert min(float(d[k]) for k in ['slack','budget','width'])>0
 rec=dict(grid=grid,tag=tag,amp=amp,lo=lo,hi=hi,maxspeed=speed,phase_slack=float(d['slack']),steer_slack=float(d['budget']))
 return p,T,rec
def run(grid):
 rows=[];p,S,_=read(grid,'rest')
 for tag in ('axial','wide'):
  q,T,r=read(grid,tag)
  A=PchipInterpolator(p,S,extrapolate=False)(q)
  assert np.isfinite(A[2000:]).all()
  for gap in [1000,3000]:
   record=scan(A,T,gap)
   j=np.arange(2000,len(T));i=np.searchsorted(T,T[j]-gap,'right')-1
   j=j[i>=2000];i=i[i>=2000]
   assert record['n']==sum(i-1999)
   for key,s in [('low',-1),('high',1)]:
    u=s*(A-T*(1+record[key]*1e-6))
    assert abs(max(u[j]-np.minimum.accumulate(u[2000:])[i-2000]))<1e-7
   diag=nesting(q,p,T,S,gap)[0]
   row=dict(**r,gap=gap,whole=((A[-1]-A[2000])/(T[-1]-T[2000])-1)*1e6,nesting=diag,**record)
   print(grid,tag,gap,*[round(float(row[k]),4) for k in ('worst','i','j','whole','nesting','amp','bad')])
   rows.append(row)
 save('slow-'+grid,rows)
if __name__=='__main__':
 for grid in sys.argv[1:]:run(grid)
