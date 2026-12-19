"""Check unconstrained interior mean, local-vs-discrete reference, and baseline consistency."""
import numpy as np
for path in 'exact local sponge dt big fixed'.split():
 a=np.loadtxt(path+'.txt',skiprows=1)
 assert a.shape[1]==11 and np.isfinite(a).all()
 assert (a[::3,0]==np.r_[np.arange(0,1500.5,.5),np.arange(1510,41001,10)]).all()
 assert np.array_equal(a[:,1].reshape(-1,3),np.broadcast_to([60,120,180],(len(a)//3,3)))
 assert np.all(a[:,6:10].reshape(-1,3,4)==a[::3,6:10][:,None])
 if path=='exact':e=a
 if path=='local':
  err=np.abs(a-e)
  for r in (60,120,180):
   sub=a[:,1]==r
   print('local versus scalar extension R',r,'max differences E S Q A 50 100 150 mu',err[sub,2:10].max(0))
  prof=np.max(err[:,7])
  assert prof<1e-4
 if path=='sponge':
  d=np.loadtxt('../../round654/formation/gaussian_1e-05_.05.txt')
  b=a[(a[:,0]%500==0)&(a[:,1]==120)]
  diff=b[:,6:9]-d[:len(b),5:8]*4*np.pi
  print('common sponge E50 E100 E150 vs R654',np.max(abs(diff),0))
  assert abs(diff).max()<1e-5
print('all six radial records checked')
