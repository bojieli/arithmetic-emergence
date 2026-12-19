import numpy as np
from rank import system,Path,json
def history(d,initial):
 n=520*d;T=20*d
 k0=.20890894205034952;K=k0/d**2;H=1+k0-K
 C=12*(1+k0);gamma=.032
 A=[.08804304120602668,-.08773406624564173,-.08773406624564173,.08804304120602668]
 E=[1,(1+.04*A[0])**2,(1+.04*A[0])**2,1]
 def lap(X):
  return K*(2*X-np.roll(X,1,-1)-np.roll(X,-1,-1))+H*(2*X-np.roll(X,5,-1)-np.roll(X,-5,-1))
 def filt(X):return X-lap(X)/C
 B=np.array([[4-2*np.cos(2*np.pi*(r*i+j)/5) for i in range(5)] for r in (1,2) for j in range(5)])[:,:,None]
 x=old=initial
 u=np.zeros((10,5,n));u[:,0,:]=1
 prev=u
 y=[];p=[]
 for t in range(T):
  S=filt(x);inv=1/np.sqrt(1+S*S)
  b=S*inv
  p.append(gamma*b[0]*E[t%4])
  # Period-five transverse transport, plus unrestricted W.
  hu=K*(B*u-np.roll(u,-1,1)-np.roll(u,1,1))
  F=(2*gamma*b-1)*hu-lap(u)
  G=np.zeros(n)
  for j in (-4,-1,1,4):
   w=K*(.8 if abs(j)==1 else .2)
   z=S-np.roll(S,j)
   L=gamma*w*(b+np.roll(b,j))
   F+=L*(u-np.roll(u,j,-1))
   G+=L*z+.5*gamma*w*inv**3*z*z
  u,prev=2*u-prev+.04*(A[t%4]*u+F),u
  x,old=2*x-old+.04*(A[t%4]*x-lap(x)+filt(G-S**5/d**4)),x
  y.append(float(np.mean(u[:5,0,0]-u[5:,0,0])))
 return np.array(y),float(sum(p)/sum(E)/(5*d))
def test(d,Q,limit):
 J=Q[:-1,:limit];g=Q[-1,:limit]
 u,r,v=np.linalg.svd(J,full_matrices=True)
 s=np.sqrt(8/5)*1.e-8
 scale=np.zeros_like(g)
 scale[:len(r)]=r/s
 a=v.T@((v@g)/(scale**2+1/.003**2))
 a*=min(.003/np.linalg.norm(a,1),.25*s/np.linalg.norm(J@a))
 n=520*d
 profile=a@np.cos(2*np.pi*np.outer(np.arange(len(g)),np.arange(n))/n)
 x,p=history(d,profile);y,q=history(d,-profile)
 actual=x-y
 tangent=2*J@a
 ranks=[int(np.sum(r>r[0]*cut)) for cut in (1.e-6,1.e-10,1.e-14)]
 out=dict(coefficients=a.tolist(),singular=r.tolist(),ranks=ranks,condition_lower=float(min(1.e14,r[0]/r[-1])),
  l1=float(np.linalg.norm(a,1)),P=p-q,predicted=float(2*g@a),detector_noise=float(np.linalg.norm(actual)/s),
  linear_noise=float(np.linalg.norm(tangent)/s),nonlinear_noise=float(np.linalg.norm(actual[3:]-tangent)/s),
  early=float(max(abs(actual[:3]))),record=actual.tolist())
 print(d,limit,ranks,out['condition_lower'],out['P'],out['predicted'],out['detector_noise'],out['nonlinear_noise'],out['l1'])
 return out
if __name__=='__main__':
 out={}
 for d in (1,2,3):
  Q=np.array(system(d))
  out[d]=dict(all=test(d,Q,Q.shape[1]),smooth=test(d,Q,9))
 Path('finite.json').write_text(json.dumps(out,indent=1))
