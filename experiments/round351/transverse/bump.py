from gram import *
cases=[(R,k) for R in (2,5,10,20) for k in (0,1,2,4,8,16,32)]
def bump(R,k,x):
 z=x/R
 p=np.zeros_like(z);g=np.zeros_like(z)
 m=abs(z)<1;Q=1-z[m]**2
 e=np.exp(1-1/Q)
 p[m]=e*np.cos(k*x[m])
 g[m]=e*(-2*z[m]/(Q*Q*R)*np.cos(k*x[m])-k*np.sin(k*x[m]))
 return p,g
def evalgrid(rate,trate):
 ts=np.arange(32*trate+1)/trate
 x=np.arange(28*rate+1)/rate
 out={}
 signals=[]
 for R,k in cases:
  for w in (0.,8.):
   z=bump(R,k,w+x)[0]+bump(R,k,w-x)[0];z[0]*=.5
   signals.append(z/rate)
 signals=np.asarray(signals)
 g=[bump(R,k,x)[1] for R,k in cases]
 norm=np.linalg.norm(g,axis=1)/math.sqrt(rate)
 Z=np.stack([spec(tag,j)[0] for tag in ('01234','01214','01414') for j in (1,2)])
 W=np.stack([spec(tag,j)[1] for tag in ('01234','01214','01414') for j in (1,2)])
 Y=[]
 for t in ts:
  ids=np.searchsorted(x,c*t,side='right')
  arg=np.sqrt(Z[:,:,None]*(np.maximum(0,t*t-(x[:ids]/c)**2)))
  a=np.sum((Z*W)[:,:,None]*np.divide(j1(arg),arg,out=np.full_like(arg,.5),where=arg!=0),axis=1)
  A=a.reshape(3,2,-1)
  y=-(.5*t/c)*(A[:1]-A[1:])@signals[:,:ids].T
  Y.append(y.reshape(2,2,len(cases),2))
 V=np.asarray(Y)
 for i,tag in enumerate(('01214','01414')):
  for j,(R,k) in enumerate(cases):
   y=V[:,i,:,j,:]
   out[f'{tag}/{R}/{k}']=dict(norm=float(norm[j]),coarse=float(np.max(abs(y[::trate//2]))),fine=float(np.max(abs(y))),origin=float(np.max(abs(y[:,:,0]))),offset=float(np.max(abs(y[:,:,1]))))
 return out,V
if __name__=='__main__':
 D,H=evalgrid(32,16);E,G=evalgrid(64,16)
 for key,z in E.items():
  z['sample_change']=abs(z['fine']-D[key]['fine'])
  if z['fine']<1.e-5:print(key,z['norm'],z['fine'],z['sample_change'],flush=True)
 print('max sensitivity',np.max(abs(H-G)),flush=True)
 Path('bump.json').write_text(json.dumps(E))
