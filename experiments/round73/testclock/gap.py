from eigen import *
def coefficient(n):
 l=lam(tau/n)
 g=solve(l-fp(A),l-fp(B),l,l)
 e=[1.,(D+fp(A))/D]
 c=solve(C-fp(A),C-fp(B)-2*D,*[.05*x*x/y for x,y in zip(g,[A,B])])
 j=[.2*t*x/y for x,y,t in zip(g,[A,B],e)]
 v=solve(C-l-fp(A),C-l-fp(B)-2*D,*j)
 diagonal=sum(t*t*(.05*x*x/y**2-.2*b/y) for t,x,y,b in zip(e,g,[A,B],c))
 mix=-.5*inner(j,v)
 coef=(diagonal+mix)/inner(e,e)
 def trace(l):return matrix(l,[1.,0])[0]+matrix(l,[0,1.])[1]
 scale=(trace(-1e-5)-trace(1e-5))/(2e-5*.8**2)
 return dict(n=n,diag=diagonal/inner(e,e),mix=mix/inner(e,e),coef=coef,scale=scale,frequency_per_phi=sqrt(coef*scale))
def main():
 out={'predict':[coefficient(n) for n in [40,80,160,320,640,1280]],'direct':[]}
 print(out)
 n=40
 for phi in [.0125,.025,.05,-.05,.1]:
  _,f=prepare(n)(phi)
  M=propagator(0.,f)
  target=.8*out['predict'][0]['frequency_per_phi']*abs(phi)
  v,z,err=eigenpair(M,cmath.exp(.91j*target))
  # Near the secular block the right eigenvectors are ill conditioned.
  for _ in range(2):
   w=solve_linear(M,z+1e-10,v)
   v=[x/norm(w) for x in w]
   z=inner(M[0],v)/v[0]
  err=norm([inner(r,v)-z*x for r,x in zip(M,v)])
  d=dict(phi=phi,observed=cmath.phase(z)/.8,ratio=cmath.phase(z)/target,modulus=abs(z),residual=err)
  out['direct'].append(d);print(d)
 Path('gap.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
