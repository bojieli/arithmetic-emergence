import run
from run import *
s=(Path('../../round1254/echo/score.py')).read_text().split('def analyze')[0].replace('.3594356706798569','.6724985119639574')
exec(s)
def tests():
 rows=[];checks=[];domain=[]
 for mode in ['norm','source']:
  raw.cache_clear()
  run.mode=mode
  for key in jobs():
   h,lag,s,T=key
   a=raw(*key)
   vals=np.array([signal(a,m,method)[1:] for m in 'ab' for method in ['positive','raw']])
   checks.append(dict(mode=mode,h=h,lag=lag,s=s,end=T,amp=min(vals[:,0]),stepmin=min(vals[:,1]),stepmax=max(vals[:,2]),launch=min(a['inner']/a['non'][0]),current=min(a['inner']/a['non']),drift=max(abs(a['total']/a['total'][0]-1))))
  for h in [.25,.5]:
   for lag in [0,360,720]:
    for method in ['positive','raw']:
     t,T,y=residual(h,lag,1,method)
     _,T0,z=residual(h,lag,-1,method)
     for sign,u,p in [('pos',T,y),('neg',T0,z),('odd',t,(y-z)/2),('even',t,(y+z)/2)]:
      for start in [1200,0]:
       idx=t>=start
       for i,a in enumerate(p):
        w=score(t[idx],u[idx],a[idx])
        rows.append(dict(profile=mode,h=h,lag=lag,method=method,sign=sign,start=start,mode=i,**w))
  for s in [1,-1]:
   for method in ['positive','raw']:
    t,T,x=residual(.5,360,s,method)
    for end,ref in [(3072,3200),(3200,3200)]:
     d=residual(.5,360,s,method,end,ref)[2]-x
     domain.append(dict(mode=mode,s=s,method=method,end=end,ref=ref,age=abs(d).max(),ppm32=abs(d[:,64:]-d[:,:-64]).max()*1e6/32))
 save('checks',checks);save('scores',rows);save('domain',domain)
if __name__=='__main__':tests()
