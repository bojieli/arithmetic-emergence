import math,json
from pathlib import Path
import importlib.util
spec=importlib.util.spec_from_file_location('orig','../motion/prepare.py')
orig=importlib.util.module_from_spec(spec);spec.loader.exec_module(orig)
def cases():
 for group,amp,seed,stretch,F,L,ks in [
    ('control',1,1,1,0,False,[0,.06,.10,.15,-.1]),
    ('free',1,1,1,1,False,[0,.06,.10,.15]),
    ('empty',1,0,1,0,False,[0,.06,.10,.15]),
    ('disp',1,1,1,0,True,[0,.06,.10,.15]),
    ('light',.8,.64,1,0,False,[0,.10,.15]),
    ('heavy',1.2,1.44,1,0,False,[0,.10,.15]),
    ('narrow',1,1,.85,0,False,[0,.10,.15]),
    ('broad',1,1,1.15,0,False,[0,.10,.15]),
    ('seedhalf',1,.5,1,0,False,[0,.10,.15]),
    ('rotlow',1,1,1,0,.9,[0,.10,.15]),
    ('rothigh',1,1,1,0,1.1,[0,.10,.15])]:
  for R,N,T in [(16,270,160),(20,340,246)]:
   for k in ks:
    dt=.25
    V=(math.sqrt(1+orig.L(k)/orig.m**2) if L==True else 1 if L==False else L)
    name=f'{group}_{R}_{round(k*100)}'
    args=[N,R,dt,T,1,1,F,amp,seed,.5,1.25*R,0,k,V,stretch]
    yield dict(name=name,group=group,R=R,N=N,T=T,dt=dt,k=k,omega=orig.omega(k,dt),m=orig.m,v=orig.velocity(k,dt),args=args)
if __name__=='__main__':
 d=list(cases())
 json.dump(d,open('plan.json','w'),indent=1)
 with open('jobs.txt','w') as file:
  for z in d:print(z['name'],*z['args'],file=file)
