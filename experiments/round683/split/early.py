import numpy as np
for test,ref in [('standard','fine'),('standard','free'),('check','free'),('checkout','freeout'),('outbig','freeout'),('checklocal','free'),('reflect','free')]:
 d=np.genfromtxt(test+'.txt',names=True)
 e=np.genfromtxt('../../round680/charge/'+ref+'.txt',names=True)[:len(d)]
 assert np.array_equal(d['R'],e['R']) and np.array_equal(d['t'],e['t'])
 for R in (60,120,180):
  m=(d['R']==R)&(d['t']>=680)&(d['t']<1500)
  print(test,ref,R,'mean AQSE rmsA maxA',*['%.7g'%np.mean(d[k][m]-e[k][m]) for k in 'AQSE'], np.sqrt(np.mean((d['A'][m]-e['A'][m])**2)),max(abs(d['A'][m]-e['A'][m])))
