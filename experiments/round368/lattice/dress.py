from batch import *
jobs=[]
for R,N,T in [(16,230,800),(20,280,1240),(28,370,1200)]:
 for name,seed,exe in [('local',1,'local'),('dressed',1,'dressed'),('dbare',0,'dressed')]:
  jobs.append(job(name+str(R),R,N,T,seed=seed,exe=exe))
 if R==28:jobs.append(job('empty28',R,N,T,seed=0,exe='channel'))
run(jobs)
