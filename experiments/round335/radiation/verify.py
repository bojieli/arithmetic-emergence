import stable as S,emit,weights as W
from emit import *
orig=emit.V
def vertex(n,p,q,old=False):
 return scale(orig(n,p,q,old),sqrt(W.weight(n,p,1)*W.weight(n,q,1)))
emit.V=S.V=vertex
for n in (4,8,16,32,64):
 p,k,q,u=W.balanced(n,None)
 B=source(n,k,u)[1]
 expected=mul(W.defect(n,(p,k,q,u),1),contract(B,vertex(n,p,q)))
 for j,d in enumerate([(1,2,3),(1,-3,2),(-2,3,1)]):
  def run(t):return S.test(n,(None,None,norm(d)),t)[0]
  a=run(1e-5);b=run(1e-6)
  y=mul(plus(mul(b,10),a,-1),1/9)
  print(n,j,length(expected),length(y),length(plus(y,expected,-1))/length(expected))
