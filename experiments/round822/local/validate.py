import numpy as np
from score import T,idx,c
rng=np.random.default_rng(822)
path=np.frombuffer(bytes.fromhex(open('traces.txt').readlines()[1].split()[-1]),'u1')
b=T[path].copy()
strain=np.ones_like(b)
dissipation=0
energy=lambda:np.mean(b*strain**2)
start=energy()
def tick(s):
  f=b*s
  df=np.roll(f,-1,axis=0)-f
  ds=.22*(df-np.roll(df,1,axis=0))
  return s+ds,.44*np.mean(df**2)-np.mean(b*ds**2)
for step in range(2048):
 strain,loss=tick(strain)
 assert loss>=0
 dissipation+=loss
assert abs(start-dissipation-energy())<2e-14
print('constant path energy before, after, accumulated loss, residual',start,energy(),dissipation,start-energy()-dissipation)
assert np.max(abs(strain.mean(0)-1))<1e-13
print('fixed path maximum mean error',np.max(abs(strain.mean(0)-1)))
D=np.genfromtxt('data.txt',names=True)
assert len(D)==704+320+32+256+128+64
print('rows, max mean error',len(D),D['defect'].max())
for s in (0,1,2,3,4,5,6,7,8,9,10):
 for n in sorted(set(D['ticks'][D['sensor']==s])):
    a=D[(D['sweep']==10)&(D['sensor']==s)&(D['ticks']==n)]
    print('sensor ticks n',s,int(n),len(a),'accepted workup uphill',a['accepted'].sum(),a['workup'].sum(),a['increases'].sum(),'median E, dissipation, net work',*[np.median(a[p]) for p in ['E','dissipated','work']])
t=np.loadtxt('cooldown.txt',skiprows=1,usecols=[0,1,3])
for n in [512,1024]:print('cooldown',n,'attempts min median max',np.quantile(t[t[:,2]==n,0],[0,.5,1]))
for l in [8,16,32]:
 for s,n in [(0,64),(3,0),(4,0)]:
    a=D[(D['sensor']==s)&(D['ticks']==n)&(D['sweep']==10)&(D['seed']<l)]
    print('first',l,'sensor',s,'gap Wrms',*[np.median(a[k]) for k in ['gap','Wrms']])
