from panel import run
for N in (400,500):
 for f in ([3,4,1] if N==400 else [3,4]):
  run('vol%d_%d'%(N,f),f,N=N,free=int(f==1))
