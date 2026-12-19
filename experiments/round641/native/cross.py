import numpy as np
from scipy.optimize import brentq
for p in ['r641_r642','r641_r644']:
 d=np.load('mixed_1e-05_1_.05_'+p+'.npz');t=d['t'];L=d['lines']
 # use measured coefficients and rates from compare
 vals=np.array([[9.567e-6,3.172e-6,.00557],[9.843e-6,.821e-6,.01191],[6.064e-6,3.073e-6,.00300],[7.795e-6,1.63e-6,.00233]])
 def loss(x):return sum(P*c*c*np.expm1(2*g*x)/(2*g) for g,c,P in vals)/18.038
 print(p)
 for u in [.0001,.001,.01,.1]:
  print(u,brentq(lambda x:loss(x)-u,0,3e6))
