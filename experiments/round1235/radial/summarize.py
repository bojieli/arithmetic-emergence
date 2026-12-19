from validate import *
z=np.genfromtxt('adapted_energy.csv',delimiter=',',names=True)
for r in [1,.8,1.25]:
 a=[z[(z['i']==i)&(z['r']==r)&(z['n']==22)] for i in [0,1]]
 s=sum(u['local'] for u in a)
 print(r,min(s/sum(u['total'] for u in a)),min(s/2),[min(u['local']) for u in a])
for m,a in zip(masses,coeff):
 assert np.max(abs(design(m,.2,.76)-a))<1e-8
 print('norm',.2*np.sum(a*a/(1+2*np.arange(len(a)))))
