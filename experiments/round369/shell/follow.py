from panel import run
for suffix,N,T,dt in [('long',230,3200,.25),('wide',290,1600,.25),('fine',230,800,.125)]:
 for f in (3,4,1):run(suffix+str(f),f,N=N,T=T,dt=dt,free=int(f==1))
