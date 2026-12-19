from pathlib import Path
import numpy as np
full=Path.cwd().name=='full'
def evaluate(p):
 a=np.loadtxt(p)
 assert a.shape[1]==11 and np.isfinite(a).all() and np.array_equal(a[:,0],np.arange(len(a))*500)
 print(p,'t',a[-1,0])
 if len(a)!=20001:return
 e=a[:,5:8];b=e[-200:].mean(0);r=b/np.median(e[60:81],axis=0)
 print('retention',r,'late',b*4*np.pi)
 if full and "0.001" in str(p):
  x=a[:,1]/a[:,2]
  print('transverse fraction norm peak post40k late',x.max(),x[80:].max(),x[-200:].mean())
 return r
for tag in (['pair5','pair6'] if full else ['orbit1','orbit4','pair6']):
 rows=[]
 for side in 'ab':
  name=tag+side
  p=Path(name+('_0.001_.05.txt' if full else '_1e-05_.025.txt'))
  ref=Path('../../round'+('681' if tag.startswith('orbit') else '678')+'/rotation')/(name+'_1e-05_.05.txt')
  v=evaluate(p);w=evaluate(ref)
  if v is not None:
   rows.append([v,w]);print('drift',v-w)
 if len(rows)==2:
  u,v=np.array(rows[0])-rows[1]
  print(tag,'A-B',u,'reference',v,'diff',u-v,'pass',u[1]>0 and abs(u[1]-v[1])<.02)
