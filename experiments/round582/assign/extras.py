from batch import *
kinds=('neutral','charged','common','width','Y','gradient','mesh')
jobs=[]
for h,dt,v,R,w,e,parts in [(2.,.2,.5,1210,.394591845,.01,kinds),(2.5,.25,.5,1210,.394591845,.005,kinds),(2.5,.25,.5,1210,.407,.01,kinds),(2.5,.25,.25,1210,.394591845,.01,kinds),(2.5,.125,.5,1210,.394591845,.01,kinds[:3]),(2.5,.25,.5,1600,.394591845,.01,kinds[:3])]:
 for k in parts:
  for speed in (v,0.):
   if not speed and k=='gradient':continue
   for sign in (-1,1):
    case=(h,dt,speed,sign*e,k,2100,R,w)
    if case not in jobs:jobs.append(case)
with ThreadPoolExecutor(5) as p:list(p.map(trial,jobs))
