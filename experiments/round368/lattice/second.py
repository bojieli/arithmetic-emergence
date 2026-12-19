from batch import *
jobs=[]
for e in ('canon64','canon','sim'):
 jobs.append(job('audit'+e,16,50,2,.25,0,exe=e))
for R,N,T in [(16,230,400),(20,280,600)]:
 jobs.extend([job('q'+str(R),R,N,T,exe='canon'),job('empty'+str(R),R,N,T,seed=0,exe='canon')])
jobs.extend([job('double16',16,230,400,exe='canon64'),job('q28',28,370,1200,exe='canon'),job('q40',40,520,2000,exe='canon'),job('empty40',40,520,2000,seed=0,exe='canon'),job('free40',40,520,2000,linear=1,exe='canon')])
run(jobs)
