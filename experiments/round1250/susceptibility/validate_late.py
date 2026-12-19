from score import *
rows=[]
for h in (.25,.5):
 plus,minus=[np.loadtxt(f'../../round1253/late/errors{h}_{b}.csv',delimiter=',') for b in (.02,-.02)]
 t=plus[:,0]
 q=np.load(f'g_{h}_4_4096.npz')['y'][:len(t)]
 z=.02*(q[:,[3,7]]-shift(t)[:,None])
 for name,x in [('pred',z),('odd',(plus[:,1:]-minus[:,1:])/2),('even',(plus[:,1:]+minus[:,1:])/2),('odd-pred',(plus[:,1:]-minus[:,1:])/2-z)]:
  for k,u in enumerate((x[:,0],x[:,1],x[:,1]-x[:,0])):
   v=u[960:]
   rate=(v[64:]-v[:-64])*1e6/32
   i=np.argmax(abs(rate));hit=np.flatnonzero(abs(rate)>500)
   rows.append(dict(h=h,kind=name,mode=k,rate=rate[i],start=t[i+960],first=t[hit[0]+960] if len(hit) else None,peakage=max(abs(v)),final=v[-1],slope=np.polyfit(t[960:],v,1)[0]*1e6,at1364=u[2728],at1696=u[3392],at1509=rate[3019-960],at1515=rate[3031-960]))
save('latecheck',rows)
