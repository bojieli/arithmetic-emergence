import sys,json
sys.path.insert(0,'../motion')
from prepare import L,omega,velocity,m
def cases():
 for group,lin,bc,ks in [('base',0,1,[0,.06,.10,.15]),('free',1,1,[0,.06,.10,.15]),('closed',0,0,[0,.15])]:
    for R,N,T in [(16,450,320),(20,560,492)]:
        for k in ks:
            dt=.25
            name=f'{group}_{R}_{round(k*100)}'
            args=[N,R,dt,T,1,bc,lin,1,1,.5,1.25*R,0,k,1,1]
            yield dict(name=name,group=group,R=R,N=N,T=T,dt=dt,k=k,omega=omega(k,dt),m=m,v=velocity(k,dt),args=args)
if __name__=='__main__':
 d=list(cases())
 json.dump(d,open('plan.json','w'),indent=1)
 with open('jobs.txt','w') as file:
  for z in d:print(z['name'],*z['args'],file=file)
