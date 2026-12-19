from sensor import *
def fit(u,v):
 # min maximum component distance from u to r v, 0≤r≤1.
 a=np.where(v>=0,u,-u);b=abs(v)
 gap=np.max(np.maximum(-a,a-b),axis=-1)
 x=a[...,None]*b[...,None,:]
 y=b[...,None]+b[...,None,:]
 f=np.divide(abs(x-x.swapaxes(-1,-2)),y,out=np.zeros_like(x),where=y!=0)
 return np.maximum(gap,np.max(f,axis=(-1,-2)))
def run():
 M=matrix(panel)
 M0=matrix(['00000'])[0,0]
 lam,U=np.linalg.eigh(M);l,V0=np.linalg.eigh(M0);assert min(l)>-1e-12;l=np.maximum(l,0)
 out={}
 for carrier in (4,8,16,32):
  k,G,cost=weights(carrier)
  D=get(U,lam,k,G,96)
  B=(V0*V0[0].conj())@scalar(l,k,G).reshape(25,-1)
  T=np.exp(2j*np.pi*np.arange(5)[:,None]*np.array([1,2])[None,:]/5)
  A=(2*np.einsum('rhxpt,zh->rxptz',D,T).real+B.real.reshape(1,25,3,8,1))/5
  A=np.sort(A,axis=-1)
  x=A[:1];y=A[1:]
  err=np.max(abs(x-y),axis=-1)
  drift=.5*np.minimum(fit(x,y),fit(y,x))
  groups={}
  for name,val in [('unit',err),('drift',drift)]:
   for lab,sites0 in [('inner',[21,6]),('outer',[16,11]),('four',columns),('full',range(25))]:
    gap=val[:,sites0].max(axis=(1,2,3))
    tag=alts[np.argmin(gap)]
    z=dict(minimum=float(gap.min()),tag=tag,miss=int(np.sum(gap<=2e-6)))
    print(carrier,name,lab,z,flush=True)
    groups[name+'/'+lab]=z
  out[carrier]=groups
 Path('scramble.json').write_text(json.dumps(out))
if __name__=='__main__':run()
