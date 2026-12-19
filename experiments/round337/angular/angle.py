import sys,inspect
sys.path.insert(0,'../../round335/radiation')
import stable as S,emit,weights as W
from emit import *
src=inspect.getsource(S.M.test).replace('legs(n,p,q,K,B)','improved(n,p,q,K,B,R)').replace('legs(n,k,u,S,H)','improved(n,k,u,S,H,R)').replace('return div(d,full),length(div(d,full))/(length(d)*size(full)),err','return div(d,full),div(d,add(J,M)),mul(d,(R[1]/t)**2)')
exec(src,S.__dict__)
orig=emit.V
def vertex(n,p,q,old=False):
 return scale(orig(n,p,q,old),sqrt(W.weight(n,p,mode)*W.weight(n,q,mode)))
emit.V=S.V=vertex
axes=[(1,2,3),(1,-3,2),(-2,3,1),(4,1,2),(2,4,-1),(-1,1,4)]
for mode in (0,1):
 for n in (4,8,16,32,64):
  p,k,q,u=W.balanced(n,None)
  B=source(n,k,u)[1]
  expected=mul(W.defect(n,(p,k,q,u),mode),contract(B,vertex(n,p,q)))
  for i,d in enumerate(axes):
   for sign in (-1,1):
    for t in (.01,.001,.0005,.00025,.000125):
     y,c,z=S.test(n,(None,None,mul(norm(d),sign)),t)
     print(mode,n,i,sign,t,length(expected),length(y),*mul(plus(y,expected,-1),1/t),*mul(c,1/t),*mul(z,1/t))
