from run import *
jobs=[('fine'+str(i),'sync',N,2400,.125,800,.8,0,0)for i,N in enumerate([.25,.5])]
jobs.extend([('mid05','sync',.5,2400,.25,800,.8,0,0),('wall','sync',.25,2400,.5,6400,.8,1,0),('time','sync',.25,2400,.5,6400,.4,0,0)])
for mode in ('sync','lag','free'):
 jobs.extend([('large'+mode,mode,.25,4800,.5,12800,.8,0,0),('mid'+mode,mode,.25,2400,.25,6400,.8,0,0)])
run(jobs)
