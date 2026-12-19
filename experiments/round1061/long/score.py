import numpy as np
from itertools import combinations
active=slice(380,6141)
rms=lambda x:np.sqrt(np.mean(x*x,axis=0))
curves=[]
for q,omega,pred,prev in zip(['l','m','p','414'],[.407,.394591845,.394591845,.414],[13.928,14.143,13.04,40.078],[27.0421,25.2375,28.6887,52.6931]):
 z=[np.load(f'{q}_5760_{s}.npz') for s in [1,-1]]
 a,b=[d['e']*1e6 for d in z]
 t=z[0]['b']
 B=np.r_[0,np.cumsum((t[:-1]+t[1:])/2)]*1e6
 assert abs(B[-1]-356118.75)<1e-5
 x=omega*.0625/2
 g=x/np.sqrt(1-x*x)/np.arcsin(x)-1
 odd=(a-b)/2
 e=np.stack([a,b])
 u=np.concatenate(e[:,active])
 print(q,'rms',rms(u),'improved',rms(u)[1]<prev,'odd',rms(odd[active]),'forecast pass',abs(rms(odd[active])[1]-pred)<10,'late',e[:,6349:6430].mean(1))
 curves.append(np.stack([e,e-np.array([1,-1])[:,None,None]*g*B[None,:,None]]))
for k in [0,1]:
 d=np.concatenate([np.concatenate((a-b)[k,:,active]) for a,b in combinations(curves,2)])
 print('step subtracted',k,'pairwise',rms(d),'pass',rms(d)[1]<37.106)
