import numpy as np
from pathlib import Path
c=.712768189823743;Q=.8879636367810232
def get(n,tag):
 f=Path(str(n))/f'tour_{tag}_.04.txt' if n!=769 else Path('../../round769/distances')/f'tour_{tag}_.04_760_2.txt'
 a=np.loadtxt(f);m=3 if tag=='iso' else 6
 x=a[:len(a)//m*m].reshape(-1,m//3,3,8)[:,:,1,:]
 assert np.all(x[:,:,0]==np.arange(len(x))[:,None]) and np.all(x[:,:,2]==36)
 return x
for n,v in [(769,.715473904),(770,.716661455),(771,.739785923),(775,.715473904)]:
 s=get(n,'iso')
 times=[]
 for d in range(200,321,20):
  p=get(n,'pair'+str(d))
  t=min(len(s),len(p))
  y=(s[:t,:,7]-p[:t,:,7])*d/(c*Q)
  assert np.max(abs(y[0]))<1e-10
  row=[]
  for a in [.1,.5,.9]:
   hit=np.all(np.lib.stride_tricks.sliding_window_view(y,3,axis=0)>a,axis=2)
   ix=hit.argmax(axis=0)
   if not hit.any(0).all():row.append(np.nan);continue
   i=np.arange(2)
   row.append(np.mean(ix-1+(a-y[ix-1,i])/(y[ix,i]-y[ix-1,i])))
  times.append(row)
  print(n,d,t-1,np.round(row,4),'min norm max width',np.min(p[:,:,5]/p[0,:,5]),np.max(p[:,:,4]/p[0,:,4]))
 if np.isfinite(times).all():
  speed=1/np.polyfit(np.arange(200,321,20),times,1)[0]
  print('speeds',speed,'relative errors to cell',speed/v-1,'to common',speed/c-1)
