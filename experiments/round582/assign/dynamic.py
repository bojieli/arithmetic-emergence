import numpy as np,glob
for family,T in [('mixed',707.23),('pure',731.79),('weak',1731.77)]:
 for R,dt in ([(400,.05),(750,.05),(400,.025)] if family=='mixed' else [(400,.05)]):
  a,b=[np.load(f'../../round571/sensitivity/{family}_{m}_{R}_{dt}.npz') for m in ('neutral','charged')]
  print(family,R,dt)
  for start,end in [(0,60),(60,200),(200,2050),(1000,6400)]:
   t=np.arange(start,end+1)
   A,B=[d['a'][t] for d in (a,b)]
   X=np.stack([np.ones_like(t),t-t.mean(),np.cos(2*np.pi*t/T),np.sin(2*np.pi*t/T)],axis=1)
   osc=lambda y:np.linalg.lstsq(X,y,rcond=None)[0][-2:]
   ratio=lambda a,b:a@(a+b)/((a+b)@(a+b))
   dc=A.mean()/(A+B).mean()
   print(start,end,'mean frac %.5f full frac %.5f osc frac %.5f asym %.5f'%(dc,ratio(A,B),ratio(osc(A),osc(B)),np.linalg.norm(A-B)/np.linalg.norm(A+B)))
