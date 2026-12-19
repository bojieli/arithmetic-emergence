import numpy as np
for step in ['.05','.025']:
 rows=[]
 for name in ['equalpair','spair']:
  a=np.loadtxt(('../../round669/rotation/' if step=='.05' else '')+name+'_1e-05_'+step+'.txt')
  assert a.shape==(20001,11) and np.isfinite(a).all() and np.array_equal(a[:,0],np.arange(20001)*500)
  e=a[:,5:8]*4*np.pi
  late=e[-200:].mean(0)
  rows.append(np.r_[late/np.median(e[60:81],0),late])
  print(step,name,rows[-1])
 delta=rows[1]-rows[0]
 print('swap minus base',delta,'pass',delta[1]>=.03 and delta[4]>0)
