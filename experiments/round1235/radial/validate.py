from scan import *
from adapted import coeff
install(coeff)
def analyze(i,r,n,grid,dt):
 if r==1:
  a=free(i,n)
  return [dict(i=i,r=r,t=j/4,n=n,total=1,local=v,ratio=v) for j,v in enumerate(a)]
 return run(i,r,n,grid,np.arange(0,256.01,dt))
if __name__=='__main__':
 rows=[];tim=[]
 for r in [1,.8,1.25]:
  if r!=1:
   y,z=[timing(i,r,48,24) for i in [0,1]]
   for start in [0,200]:
    tim.append(dict(r=r,start=start,err0=y[0][960],err1=z[0][960],amp=min(y[1],z[1]),minstep=min(y[2],z[2]),maxstep=max(y[3],z[3]),**stat(r,0,start,[y[0],z[0]])))
   save('adapted_timing',tim)
  for i in range(2):
   for n,g,dt in [(22,(11,13,7,10),.25),(32,(16,18,10,16),4)]:
    z=analyze(i,r,n,g,dt)
    rows.extend(z)
    print(min(z,key=lambda y:y['ratio']),flush=True)
    save('adapted_energy',rows)
