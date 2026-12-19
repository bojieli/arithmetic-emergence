from batch import *
jobs=[]
for h,dt in [(2.5,.25),(2.,.2),(1.5,.2)]:
 for e in (.005,.01,.02):
  for speed in (.5,0.):
   for sign in (-1,1):jobs.append((h,dt,speed,e*sign,'common',2100,1210,.394591845))
with ThreadPoolExecutor(5) as p:list(p.map(trial,jobs))
