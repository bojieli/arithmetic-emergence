from pathlib import Path
import math,json,struct
m=struct.unpack('d',Path('profile16.bin').read_bytes()[:8])[0]
def L(k):
 a=sum(w*(1-math.cos(j*k)) for j,w in zip([1,4,6,9,11,14,16],[73920,13860,-9240,-2464,2016,264,-231]))/(4*78125)
 v=2-2*math.cos(5*k)
 return a+v/25+v*v/300
def omega(k,dt):
 return 2/dt*math.asin(.5*dt*math.sqrt(m*m+L(k)))
def velocity(k,dt):return (omega(k+1e-6,dt)-omega(k-1e-6,dt))/2e-6
def prepare():
 for group,seed,lin,ratio,extra,dt,prec,ks in [
  ('base',1,0,False,0,.25,'single',[0,.03,.06,.10,.15,-.1]),
  ('wide',1,0,False,100,.25,'single',[0,.06,.10,.15]),
  ('free',1,1,False,0,.25,'single',[0,.06,.10,.15]),
  ('empty',0,0,False,0,.25,'single',[0,.06,.10,.15]),
  ('disp',1,0,True,0,.25,'single',[0,.06,.10,.15]),
  ('half',1,0,False,0,.125,'single',[0,.10,.15]),
  ('double',1,0,False,0,.25,'double',[0,.10,.15])]:
  for R,N,T in [(16,270,160),(20,340,246)]:
   for k in ks:
    vel=velocity(k,dt)
    V=math.sqrt(1+L(k)/m**2) if ratio else 1.
    name=f'{group}_{R}_{round(k*100)}'
    args=[N+extra,R,dt,T,1,1,lin,1,seed,.5,1.25*R,0,k,V]
    yield dict(name=name,group=group,R=R,N=N+extra,T=T,dt=dt,k=k,prec=prec,omega=omega(k,dt),m=m,v=vel,args=args)
if __name__=='__main__':
 d=list(prepare())
 json.dump(d,open('plan.json','w'),indent=1)
 with open('jobs.txt','w') as f:
    for x in d:print(x['name'],x['prec'],*x['args'],file=f)
