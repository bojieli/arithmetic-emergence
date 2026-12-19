from operators import *
def basis_odd(x,n):
 z=np.ones((n+1,len(x)))
 z[1]=a-x+1
 g=temporal(np.arange(n))
 for i in range(1,n):z[i+1]=(g[i]-x)*z[i]-z[i-1]
 return z
def response_odd(x,n):
 assert n%4==0
 h=a-x;g=b-x
 q=h-1;v=g*q-1;y=g*v-q;z=h*y-v
 tr=(y+z)*.5
 th=np.arccos(np.minimum(tr,1))
 q=h+1;v=g*q-1;y=g*v-q;z=h*y-v
 return np.cos((n//4)*th)+(z-tr)*np.where(th>0,np.sin((n//4)*th)/np.where(th>0,np.sin(th),1),n//4)
def fit_odd(d):
 x,q=targets(d)
 result=np.zeros((8,3,160*d+1))
 stats=[]
 cap=.04*(4*(1+K0)+8*K0/d**2)
 for i,n in enumerate(np.arange(20*d,160*d+1,20*d)):
  nodes=cap*.5*(1+np.cos((np.arange(n+1)+.5)*np.pi/(n+1)))
  U,S,Vh=svd(basis_odd(nodes,n),full_matrices=False,check_finite=False)
  keep=S>S[0]*1.e-11
  y=q@response_odd(nodes[None,:]+x[:,None],n)
  C=((y@Vh[keep].T)/S[keep])@U[:,keep].T
  result[i,:,:n+1]=C
  test=cap*.5*(1+np.cos(np.arange(4*n+5)*np.pi/(4*n+4)))
  z=q@response_odd(test[None,:]+x[:,None],n)
  err=C@basis_odd(test,n)-z
  stats.append(dict(rank=int(keep.sum()),norm=float(np.max(abs(C).sum(axis=1))),error=float(np.max(abs(err)))))
 print(d,'error',max(g['error'] for g in stats),'norm',max(g['norm'] for g in stats),flush=True)
 return dict(stats=stats,odd=result.tolist())
if __name__=='__main__':
 Path('odd.json').write_text(json.dumps({d:fit_odd(d) for d in (1,2,4,8)}))
