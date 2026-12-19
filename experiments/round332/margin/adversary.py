from allrows import *
from scipy.optimize import linprog
def w_axis(d):
 k=np.arange(300*d+1)
 K=K0/d**2
 return .16*(K*np.sin(np.pi*k/(600*d))**2+(1+K0-K)*np.sin(np.pi*k/(120*d))**2)
def predict(d,tag,x,convolved):
 out=[]
 for j in (1,2):
  a,w=compressed(tag,d,j)
  if convolved:
   b,z=compressed(r['ref'],d,0)
   a=(a[:,None]+b).ravel();w=(w[:,None]*z).ravel()
  out.extend(w@response(a[:,None]+x,n) for n in range(20*d,160*d+1,20*d))
 return np.array(out)
def fit(A):
 m,n=A.shape
 scales=np.max(abs(A),axis=1)
 B=A/np.maximum(scales,1.e-10)[:,None]
 opt={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9}
 result=linprog(np.zeros(n),A_eq=np.r_[B,np.ones((1,n))],b_eq=np.r_[np.zeros(m),1],method='highs',options=opt)
 if result.success:
  w=np.maximum(0,result.x);w/=w.sum()
  return w,float(np.max(abs(A@w)))
 result=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[np.r_[A,-A],-np.ones(2*m)],b_ub=np.zeros(2*m),A_eq=np.r_[np.ones(n),0][None,:],b_eq=[1],method='highs',options=opt)
 if not result.success:return None,None
 w=np.maximum(0,result.x[:n]);w/=w.sum()
 return w,float(np.max(abs(A@w)))
def direct(d,tag,x,p):
 out=[]
 for j in (0,1,2):
  a,w=spectrum(tag,d,j)
  out.append(basis((a[:,None]+x).ravel(),160*d)@(w[:,None]*p).ravel())
 return np.array(out)
def trial(d):
 ref=r['ref']
 A=w_axis(d)
 # Search one Nyquist lobe initially, expanding to the full W lattice if needed.
 out=[];chosen=None
 for length in [60*d+1,len(A)]:
  x=A[:length]
  p0,p1=(predict(d,ref,x,k) for k in (False,True))
  for tag in ['01034','01231','01224']:
   d0=p0-predict(d,tag,x,False);d1=p1-predict(d,tag,x,True)
   for label,Q in [('joint',np.r_[d0,d1]),('filtered',d1)]:
    w,e=fit(Q)
    item=dict(tag=tag,length=length,kind=label,error=e)
    out.append(item)
    if e is not None and e<=1.e-7:
     nz=np.flatnonzero(w>1.e-14)
     signal=direct(d,ref,x[nz],w[nz]);alt=direct(d,tag,x[nz],w[nz])
     delta=signal-alt
     M=np.array(op[str(d)]['band'])[:,0]
     item.update(freq=nz.tolist(),weights=w[nz].tolist(),direct=float(np.max(abs(delta[:,20*d::20*d]))),filtered=float(np.max(abs(delta@M.T))),intermediate=float(np.max(abs(delta[:,10*d::20*d]))),full=float(np.max(abs(delta))))
     if chosen is None or label=='joint':chosen=(item,signal,alt)
     break
   if chosen is not None and chosen[0]['kind']=='joint':break
  if chosen is not None and chosen[0]['kind']=='joint':break
 if chosen:
  item,x,y=chosen
  M,_=make(d)
  item['score']=score(np.array([x,y]),M,d)
  print('success',d,item['kind'],item['tag'],item['length'],len(item['freq']),item['direct'],item['filtered'],item['full'],item['intermediate'],item['score']['states'],flush=True)
 else:print('none',d,min([v['error'] for v in out if v['error'] is not None] or [None]),flush=True)
 return out
if __name__=='__main__':
 Path('attack.json').write_text(json.dumps({d:trial(d) for d in (1,2,4,8)},indent=1))
