from focus import *
jobs=[(8,1,a,b,1,1,.001,120,.15,1)for a in range(-1,5)for b in range(-1,5)if a!=2]
jobs+=[(d,q,3,b,s,1,g,120,.15,1)for b in range(5)for d,q,s,g in [(8,1,1,0),(8,1,-1,.001),(8,-1,1,.001),(16,1,1,.001)]]
jobs+=[(16,1,-1,-1,0,1,.001,120,.15,1)]
runjobs(jobs,'validation')
