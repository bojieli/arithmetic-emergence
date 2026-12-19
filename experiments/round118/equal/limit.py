from model import *
import json
from functools import lru_cache
ta0=D('.64')
dA,dB=linear([[C-25-fp(A),D(25),ga*ga/(10*A)],[D(25),C-75-fp(B),gb*gb/(10*B)]])
def sat(x):return x/(1+x*x).sqrt()
def tr(M):return M[0][0]+M[1][1]
@lru_cache(None)
def coeff(P,ch,gamma=g0):
 I=[[D(1),D(0)],[D(0),D(1)]]
 Z=[[D(0),D(0)],[D(0),D(0)]]
 L=H=I
 J=G=T=Z
 for u,du,g in [(A,dA,ga),(B,dB,gb),(-B,-dB,gb),(-A,-dA,ga)]:
  b=sat(g*P)
  x=2+tau*fp(u)
  U=[[x,-1],[1,0]]
  V=[[x-tau*C*(1-2*gamma*b*ch),-1],[1,0]]
  X=[[tau*g/(5*u),0],[0,0]]
  Y=[[tau*(du/(5*u)-g*g/(10*u*u)),0],[0,0]]
  T=plus(mult(U,T),plus(mult(X,G),mult(Y,L)))
  J=plus(mult(U,J),mult(X,H))
  G=plus(mult(V,G),mult(X,L))
  L=mult(U,L);H=mult(V,H)
 d=2+tr(H)
 m=det(plus(J,adj([[-x for x in row] for row in G])))
 beta=-(tr(T)+m/d)/ta0
 x,y=1+eta,1+1/eta
 aa,bb=tau*(x*y*y-x-y),tau*(y*x*x-y-x)
 alpha=2*(aa*(1-2*gamma*sat(P*ga))+bb*(1-2*gamma*sat(P*gb)))/ta0
 return alpha,beta,d
def H2(L,P,ch):
 alpha,beta,d=coeff(P,ch)
 return alpha*L+P*P*beta
def check():
 out=[]
 for j in [12,16,20]:
  e=D(2)**-j
  for P in [D(m)*s for m in ['.001','.1','1','5'] for s in [-1,1]]:
   for ch,L in [(0,D(0)),(0,k0*raw.ell),(1,k0*raw.ell)]:
    a,b,d=coeff(P,ch)
    pred=H2(L,P,ch)
    m,disc,t=transfer(L*e**2,e,P,ch,blocks=True)
    assert disc>0 and t>0
    obs=(omega(m+disc.sqrt())/e)**2
    out.append(dict(j=j,phi=float(P),charged=ch,L=float(L),alpha=float(a),beta=float(b),
                    denominator=float(d),error=float(abs(obs/pred-1)),H2=float(obs),expected=float(pred)))
  print(j,max(r['error'] for r in out if r['j']==j))
 for P in [D(m)*s for m in ['.001','.1','1','5'] for s in [-1,1]]:
  print(P,*[float(coeff(P,i)[1]) for i in [0,1]],float((H2(k0*raw.ell,P,1)/H2(k0*raw.ell,P,0)).sqrt()-1))
 Path('limit.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':check()
