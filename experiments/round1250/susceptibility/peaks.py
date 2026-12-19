from score import *
rows=[]
for p in sorted(Path('.').glob('g_*_4096.npz')):
 g=np.load(p)['y']
 t=g[:,0];h=p.stem.split('_')[1]
 y=.02*(g[:,[3,7]]-shift(t)[:,None])
 for end in [3072,4096]:
  for l in [480,768]:
   for k,z in enumerate([y[:,0],y[:,1],y[:,1]-y[:,0]]):
    w=(t>=l)&(t<=end)
    u=z[w];v=t[w]
    pk=0
    for i in range(len(u)-64):
     rates=1e6*(u[i+64:]-u[i])/(v[i+64:]-v[i])
     j=np.argmax(abs(rates))
     if abs(rates[j])>abs(pk):
      pk=rates[j];a=v[i];b=v[i+64+j]
    r=1e6*(u[64:]-u[:-64])/32
    hits=v[:-64][abs(r)>500]
    rows.append(dict(h=h,start=l,end=end,mode=k,worst=pk,left=a,right=b,firsthit=hits[0] if len(hits) else '',age=u[-1],minimum=min(u),minat=v[np.argmin(u)],maximum=max(u),maxat=v[np.argmax(u)]))
save('lateforecast',rows)
