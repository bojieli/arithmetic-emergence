import numpy as np
from scipy.integrate import cumulative_trapezoid as cum
def read(root):
 a,b=[np.fromfile(root+'998'+tag+'.dat').reshape(961,13,125)[:,5].mean(1) for tag in ['plus','minus']]
 return .5*np.stack([a-b,a+b],axis=-1)*1e6
S=read('../../round996/neutral/')
C=read('../../round1003/screen/')
P=read('')
for start,end in [(760,840),(800,880),(840,920),(880,960)]:
 print(start,end,'age odd/even for series,screened,projected')
 ages=np.array([cum(x,axis=0,initial=0)[start:end+1].mean(0) for x in [S,C,P]])
 print(ages)
 print('projected−series odd, projected−screened even',ages[2,0]-ages[0,0],ages[2,1]-ages[1,1])
 print('RMS of rate difference',np.sqrt(np.mean(((P-np.column_stack([S[:,0],C[:,1]]))[start:end+1])**2,axis=0)))
print('RMS full rate difference',np.sqrt(np.mean((P-np.column_stack([S[:,0],C[:,1]]))**2,axis=0)))
