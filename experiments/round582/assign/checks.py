from batch import *
jobs=[]
for h,dt,R,T,w,e in [(2.,.2,1210,2100,.407,.01),(2.5,.125,1210,2100,.407,.01),(2.5,.25,1210,2100,.407,.005),(1.5,.2,1210,2100,.394591845,.01),(2.5,.25,2420,4200,.407,.01)]:
 for k in (('neutral','charged','common','width','Y','gradient','mesh') if h==1.5 else ('neutral','charged','common')):
  for v in (.5,0.):
   if k=='gradient' and not v:continue
   for sign in (-1,1):jobs.append((h,dt,v,sign*e,k,T,R,w))
with ThreadPoolExecutor(5) as p:list(p.map(trial,jobs))
