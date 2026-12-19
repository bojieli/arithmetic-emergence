import sys
sys.path.insert(0,'../../round1030/moving')
import apply as a
import numpy as np
def measure(r,q,**kw):
 old=a.beta.copy()
 try:
  v=a.score(r,q,**kw)
  a.beta[:]=0
  a.beta[:,2]=-.046
  w=a.score(r,q,**kw)
  return np.column_stack([v[:,3:],w[:,4]])
 finally:a.beta[:]=old
if __name__=='__main__':
 for sched in ['dense','random']:
  print(sched,'odd and even columns raw empirical carrier')
  scores=[]
  for r in [969,990,985,1014,1021,1025,1037]:
   for q in ('lmp' if r in [969,985,1014] else 'p'):
    a.folders.update({1025:'time',1037:'restore'})
    try:z=measure(r,q,sched=sched)
    except FileNotFoundError:continue
    print(r,q,z.round(4))
    if r in [969,990]:scores.append(z)
  print('rms',np.sqrt(np.mean(np.array(scores)**2,axis=0)))
  for q in 'lmp':
   print('945',q,measure(945,q,sched=sched))
