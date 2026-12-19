from retune import *
rows=[]
for profile,lag in tasks():
 for h in [.5,.25]:
  for s in [-1,1]:
   a=raw(h,lag,s)
   for method in ['positive','raw']:
    t,T,y=residual(h,lag,s,method)
    peak=np.zeros(3);n=0
    for j in range(len(t)):
     k=np.searchsorted(T,T[j]-32+1e-10,side='right')
     if k==0:continue
     n+=k
     peak=np.maximum(peak,np.max(abs((y[:,j,None]-y[:,:k])/(T[j]-T[:k])),axis=1)*1e6)
    assert max(abs(peak-np.array([abs(score(t,T,Y)['peak']) for Y in y])))<1e-7
    assert (max(peak)<500)==(profile=='source')
    pre=t<=112+lag-1
    m=raw(h,720,s)
    delta=max(np.max(abs(a[v][pre]-m[v][pre])) for v in ['ar','ai','br','bi','mean'])
    i,j=[signal(a,v,method) for v in 'ab']
    rows.append(dict(profile=profile,h=h,s=s,method=method,windows=n,first=peak[0],second=peak[1],pair=peak[2],age=abs(y).max(),pre=delta,amp=min(i[1],j[1]),stepmin=min(i[2],j[2]),stepmax=max(i[3],j[3])))
save('verify',rows)
