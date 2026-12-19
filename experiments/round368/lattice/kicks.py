from batch import *
def kick(R,N,T,k,prefix='',**kw):
 name=prefix+('scr' if k==99 else ('in' if k<0 else 'out')+str(abs(k)).replace('.','p'))+'R'+str(R)
 return job(name,R,N,T,amp=k,seed=0,exe='chirp',**kw)
if __name__=='__main__':
 from selection import selected
 jobs=[job('dressed16',16,230,800,exe='dressed'),job('dbare16',16,230,800,seed=0,exe='dressed')]+selected(16,230,8000)
 for R,N,T in [(16,230,800),(20,280,1240)]:
  jobs.extend([kick(R,N,T,k) for k in (0,-1,1,-2,2,-4,4,99)])
  jobs.extend([kick(R,N,T,k,'free',linear=1) for k in (0,-1,1)])
 run(jobs)
