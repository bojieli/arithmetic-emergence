from signed import *
old=compare.folder
def obtain(r,a):
 compare.folder=old if a==.0625 else Path('holdout')
 z=np.load(compare.folder/f'0.125_4_{a}_{r}.npz')['q']
 q=z[:,[7,11]]+1j*z[:,[8,12]]
 inc=np.diff(phase(q),axis=0)
 assert inc.min()>0 and inc.max()<np.pi
 assert np.max(abs(z[:,1]/z[0,1]-1))<1e-5
 if r==1:return
 return compare.prior(r,a)[0]
for _,a in combos():
 for s in [1,-1]:obtain(1,s*a)
rows=[]
for r,a in combos():
 p,q=[predict(3,4,r,s*a)[1]['all'] for s in [1,-1]]
 b,c=[obtain(r,s*a) for s in [1,-1]]
 floor=compare.prior(r,0)
 for cat,pair in [('model',(p,q)),('obs',(b,c)),('res',(b-p,c-q)),('res_floor',(b-p-floor,c-q-floor))]:
  for name,x in split(*pair).items():rows.append(dict(r=r,a=a,key=name,case=cat,**stat(r,184,x)))
save('verified',rows)
rows=[]
for r in ratios:
 y=samples(3,4,r)[:2268,:,1:3]
 for k in [0,1]:
  u,v,z,b,g=y[:,:,k].T
  rows.append(dict(r=r,k=k+1,min=min(abs(u)),v=max(abs(A*v/u)),s=max(abs(A*A*(z+b+g)/u)),mean=max(abs(A*A*z/u))))
save('ratios',rows)
rows=[]
for r in [.8,1.25]:
 for a in [.0625,-.0625]:
  b=obtain(r,a)
  f=compare.prior(r,0)
  p=predict(3,4,r,a)[1]['all']
  i,k,g=idx(r,184)
  for name,v in [('pred',p),('obs',b),('corrected',b-f),('with_floor',p+f)]:
   gap=np.diff(v,axis=1).ravel()
   z=(gap[k]-gap[i])*g
   rows.append(dict(r=r,a=a,key=name,low=z.min(),high=z.max()))
save('extrema',rows)
