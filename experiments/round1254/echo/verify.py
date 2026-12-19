from score import *
# Check complete nonlinear odd time series against delayed sums of tangent signals.
rows=[]
for h in [.25,.5]:
 a=np.load(f'../../round1250/susceptibility/g_{h}_4_4096.npz')['y'][:6145]
 t=a[:,0]
 z=.01*(a[:,[3,7]]-delta(t)[:,None])
 for lag in [0,360,720]:
  x=z+np.concatenate((np.zeros((2*lag,2)),z[:len(t)-2*lag]))
  x=np.c_[x,x[:,1]-x[:,0]].T
  t,_,p=residual(h,lag,1,'positive')
  _,_,q=residual(h,lag,-1,'positive')
  odd=.5*(p-q)
  even=.5*(p+q)
  for start in [0,1200]:
   sl=slice(start*2,None)
   for k in range(3):
    y=(odd-x)[k,sl]
    j=np.argmax(abs(y[64:]-y[:-64]))
    rows.append(dict(h=h,lag=lag,start=start,mode=k,maxage=max(abs(y)),max32=max(abs(y[64:]-y[:-64]))*1e6/32,tmax=t[sl][j],corr=np.corrcoef(odd[k,sl],x[k,sl])[0,1],even=max(abs(even[k,sl]))))
save('waveform',rows)
# Full interval check without secant decomposition, primary successful cases.
rows=[]
for h in [.25,.5]:
 for lag in [360]:
  for s in [1,-1]:
   t,T,y=residual(h,lag,s,'positive')
   pk=np.zeros(3);n=0
   for j in range(len(t)):
    m=np.searchsorted(T,T[j]-32+1e-10,side='right')
    if not m:continue
    a=np.max(abs((y[:,j,None]-y[:,:m])/(T[j]-T[:m])),axis=1)*1e6
    pk=np.maximum(pk,a);n+=m
   dif=max(abs(pk-[abs(score(t,T,a)['peak']) for a in y]))
   assert dif<1e-7
   rows.append(dict(h=h,lag=lag,s=s,n=n,ordinary=pk[0],central=pk[1],pair=pk[2],diff=dif))
save('all_intervals',rows)
