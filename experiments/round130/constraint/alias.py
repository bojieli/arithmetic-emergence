from scan import *
from residue import residue
with open('aliases.txt','w')as out:
 print('epsilon K lambda alias_residue continuum_residue ratio pure_time_row_mismatch central_zero_count',file=out)
 for e in [1,.5,.25,.125,.0625,.03125,.015625]:
  d,F,f,l,_=symbol(20,[4,4,0],e)
  t=[0,1/sqrt(2),-1/sqrt(2),0]
  T=mat(lambda i,j:t[i]*t[j])
  assert bound(div(T,[-sqrt(l)]+d))<1e-13
  def val(F):
   g=[1]+F
   S=mat(lambda i,j:T[i][j]/sqrt(g[i]*g[j]))
   return residue(S,S,.5)
  ref=val(symbol(20,[0,0,0],e)[1])
  E,_=action(mat(lambda i,j:cos(i+j+.1)),[-.5,0,0,0],[-1]+F)
  zeros=sum(all((2*j)%20==0 for j in k)for k in product(range(20),repeat=3))
  print(e,F[0],l,val(F),ref,val(F)/ref,bound(E[0]),zeros,file=out)
