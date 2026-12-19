from core import *
def exact(m,W,a):
 w,v=widths(m,W)
 def shell(x):
  u=(24**2-x*x)/(v*v)
  return np.exp(-(x/w)**2)/(np.sqrt(np.pi)*w)*((2*m*m+c*c*(1+a*a)*x*x/w**4)*(1-np.exp(-u))+c*c*(1+a*a)/v**2*(1-(1+u)*np.exp(-u)))
 return integrate(shell,-24,24)[0],2*m*m+c*c*(1+a*a)*(.5/w**2+1/v**2)
def energies(m,W,a,n,r,time):
 w,v=widths(m,W);p,j,s,q,g,b,o=prepare(m,W,a,n);j=j/p
 norm=np.pi**1.5*w*v*v
 shift=c*path(r,0)[4*time]
 def region(inner):
  lo,hi=(shift-24,shift+24) if inner else (-210,210)
  cuts=sorted(set([lo,hi]+[c*time-y for y in [96,128,160] if lo<c*time-y<hi]))
  x,wx=np.concatenate([np.array(leg(n//3 if inner else n*2//3,l,h)) for l,h in zip(cuts,cuts[1:])],axis=1)
  delta,rho=pulse(time-x/c,r,0)
  T=time+delta[:,None]*b/2;X=x[:,None]-c*delta[:,None]*b/2
  A=(rho[:,None]**2-1)*b/2
  fields=[]
  for i in range(0,len(x),20):
   L=slice(i,i+20)
   z=o*T[L,None,:];F=q[:,None]*X[L,None,:]
   u=np.cos(z)-1j*(m/o)*np.sin(z)
   V=g[:,None]*np.cos(F)
   H=(V*u).sum(axis=1)
   HT=(-V*(o*np.sin(z)+1j*m*np.cos(z))).sum(axis=1)
   HX=(-(g*q)[:,None]*np.sin(F)*u).sum(axis=1)
   fields.append(np.array([H,(1+A[L])*HT-c*A[L]*HX,(1+A[L])*HX-A[L]*HT/c]))
  f,ft,fx=np.concatenate(fields,axis=1)*s
  if not inner:
   e=abs(ft)**2+(c*abs(fx))**2+((m*rho[:,None])**2+(c*p)**2)*abs(f)**2
   return 2*np.pi*wx@e@(j*p)/norm
  z,h=leg(16,0,1);rad=np.sqrt(24**2-(x-shift)**2)
  R=rad[:,None]*z
  kernel=j0(R[:,:,None]*p)*(j*p)
  proj=lambda F:np.sum(kernel*F[:,None,:],axis=2)
  fr=np.sum(j1(R[:,:,None]*p)*((-j*p*p)*f)[:,None,:],axis=2)
  e=abs(proj(ft))**2+c*c*(abs(proj(fx))**2+abs(fr)**2)+(m*rho[:,None])**2*abs(proj(f))**2
  return 2*np.pi*(wx*rad)@(e*R)@h/norm
 return region(True),region(False)
if __name__=='__main__':
 rows=[]
 for n in [56,72]:
  for a,W in cases():
   print(n,a,W,flush=True)
   init=np.array([exact(m,W,a) for m in masses]).sum(axis=0)
   for r in [1,.8,1.25]:
    for time in [0,128,256]:
     z=np.array([energies(m,W,a,n,r,time) for m in masses])
     inside,total=z.sum(axis=0)
     rows.append(dict(n=n,a=a,W=W,r=r,t=time,relative=inside/init[1],ratio=inside/total,ordinary=z[0,0]/z[0,1],central=z[1,0]/z[1,1],total=total/init[1],launch=init[0]/init[1]))
 save('energy',rows)
