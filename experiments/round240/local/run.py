from core import *
eps=1.e-12
def point(a):
 t=np.arange(len(a)-2)
 z=a[1:-1]
 h=z-(A[t%4]*z-(a[2:]-2*z+a[:-2])/.04)/C
 return float(np.average(.032*h/np.sqrt(1+h*h),weights=E[t%4]))
def run(d):
 J,G,e,N=basis(d)
 T=20*d
 assert len(N)==T+2 and e<1.e-12
 data={}
 for label,n in [('rest',len(G)//2),('moving',len(G))]:
  M=np.vstack((J[:,:n]/sigma,N[:,:n]/eps))
  g=G[:n]
  U,S,V=np.linalg.svd(M,full_matrices=False)
  keep=V[S>S[0]*1.e-14,:]
  v=g-keep.T@(keep@g)
  v*=min(.003/np.linalg.norm(v,1),.125/np.linalg.norm(M@v))*(1-1.e-12)
  trials=[]
  for k in range(6):
   r,h,l,a,x,i=apply(d,v)
   z,p,o,b,y,j=apply(d,-v)
   assert max(np.max(abs(i)),np.max(abs(j)))<1.e-12
   diff=np.r_[(r-z)/sigma,(x-y)/eps,(i-j).flatten()/sigma]
   dst=float(np.linalg.norm(diff))
   print(d,label,k,dst,h-p,l-o,point(x)-point(y),np.linalg.norm((x-y)/eps),np.linalg.norm((r-z)/sigma),flush=True)
   trials.append(dict(coeff=v.tolist(),distance=dst,neutral=float(np.linalg.norm((x-y)/eps)),charge=float(np.linalg.norm((r-z)/sigma)),
       sine_max=float(max(np.max(abs(i)),np.max(abs(j)))),patch=float(h-p),point=float(l-o),point_prediction=point(x)-point(y),
       predicted=float(2*g@v),sensitivity=float(np.linalg.norm(2*M@v)),a=a.tolist(),b=b.tolist(),x=x.tolist(),y=y.tolist()))
   if dst<=1:break
   v*=.5
  data[label]=trials
 return data
if __name__=='__main__':Path('results.json').write_text(json.dumps({d:run(d) for d in (1,2,3)},indent=1))
