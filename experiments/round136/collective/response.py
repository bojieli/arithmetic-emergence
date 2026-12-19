from pump import *
def force(P,A,polarization,nsteps,direct=False,source_k=k0):
 # Canonical real pump at ±P. Each real scalar probe is independent.
 q=phase(axial(source_k))
 if direct:
  z,_,bare,s=floquet(axial(source_k));pred=abs(sum(bare)/4)**2/(2*s)
 else:
  pro=line(P,A,source_k);pred=pro['signed_raw'] if source_k==k0 else 0.
  l=L(P);m=L(P[:2]+[P[2]+source_k])
  zh,u,_,s0=floquet(l);z,_,_,s=floquet(m)
  assert abs(P[2]-pi)<1e-13
  pump=u[0];oldpump=zh[0]*pump-u[1];coupling=2*A*vertex(P)[polarization]
 yp=ym=xp=xm=0j
 pstart=pfin=0j
 for j in range(nsteps):
  g=exp(-.25j*q*j)
  measured=yp if direct else coupling*(pump.conjugate()*yp+pump*ym)
  if j<nsteps//2:pstart+=measured*g.conjugate()
  else:pfin+=measured*g.conjugate()
  fp=g if direct else coupling*pump*g
  fm=0 if direct else coupling*pump.conjugate()*g
  yp,xp=z[j%4]*yp-xp+h*h*fp,yp
  ym,xm=z[j%4]*ym-xm+h*h*fm,ym
  if not direct:pump,oldpump=zh[j%4]*pump-oldpump,pump
 slope=4*(pfin-pstart)/nsteps**2
 return pred,slope.imag/h,slope.real/h
with open('response.txt','w')as out:
 print('ticks arm k_ratio predicted_signed measured_signed quadrature',file=out)
 for M in [4096,16384,65536,262144]:
  print(M,'bare',1,*force(None,None,None,M,True),file=out)
  for i,(P,A)in enumerate(pumps):
   for f in [1,.9,1.1]:
    print(M,i,f,*force(P,A,i,M,False,k0*f),file=out)
with open('cubic.txt','w')as out:
 print('pump orientation_count resonance_count plus cross mixed',file=out)
 for i,(P,A)in enumerate(pumps):
  group=[list(a*b for a,b in zip(signs,v))for signs in product([1,-1],repeat=3) for v in permutations(P)]
  pp=cc=pc=cnt=0
  for p in group:
   y=line(p,A)
   if abs(y['detuning'])<1e-10:
    cnt+=1;u,v=y['weights'];pp+=u;cc+=v;pc+=copysign(sqrt(u*v),prod(y['vertex']))
  print(i,len(group),cnt,pp/len(group),cc/len(group),pc/len(group),file=out)
