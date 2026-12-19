from batch import *
from selection import selected
from kicks import kick
jobs=[job("longboth16",16,230,8000,exe="combined")]+selected(20,280,12400,(1,))+[job('orig28',28,370,1200,exe='channel')]
jobs.extend(kick(R,N,T,99,"free",linear=1)for R,N,T in [(16,230,800),(20,280,1240)])
for name,exe in [('weak40','channel'),('dressed40','dressed')]:
 jobs.append(job(name,40,520,2000,exe=exe))
run(jobs)
