from run import *
jobs=[]
for f in ['pure','mixed','weak']:
    for h,dt,R,e in [(1,.05,400,0),(1,.05,750,0),(.5,.05,400,0),(1,.025,400,0),(1,.05,400,.001),(1,.05,400,-.001)]:
        jobs.append((f,h,dt,R,6500,e))
jobs=jobs[::6]+[j for i,j in enumerate(jobs) if i%6]
with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
