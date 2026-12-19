from radial import solve
import json
out=[]
for p,Ns in [(5,[1,.5,.25,.125,.0625,0]),(3,[1,.5,.25])]:
 for N in Ns:
  for h,b in [(.02,9),(.01,9),(.005,9),(.01,15),(.01,30)]:
   v=solve(N,p,h,hi=b)
   print(p,N,h,b,*['%.11g'%v[k]for k in ['E','rms','flux','sink','virial']])
   assert abs(v['flux']+v['sink']-1)<1e-8 and v['E']<0 and v['radial']==1 and v['slope']<0
   out.append(v)
open('results.json','w').write(json.dumps(out,indent=1))
