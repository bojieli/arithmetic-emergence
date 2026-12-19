import inspect
from scatter import *
def masscontact(A,B,co=.5):
 a,b=tr(A),tr(B)
 inner=sum(A[i][j]*B[i][j]*s[i]*s[j]for i,j in product(I,repeat=2))
 return mtx(lambda i,j: .5*eta[i][j]*(inner-co*a*b)+s[i]*s[j]*(
     co*(a*B[i][j]+b*A[i][j])-sum(s[l]*(A[i][l]*B[l][j]+B[i][l]*A[l][j]) for l in I)))
class Coupled(Study):
 strength=1
 trace=.5
src=inspect.getsource(Study.run)
src=src[src.index('def run'):].replace('   x=add(add(A,B),G)','''   m2=(self.spec(0,S[1:])[0][1]+self.spec(0,T[1:])[0][1])/2
   G=add(G,masscontact(h,b,self.trace),-m2*self.strength*self.tensor(S)*self.tensor(T)*self.tensor(R))
   x=add(add(A,B),G)''')
assert 'masscontact' in src
exec(src)
Coupled.run=run
if __name__=='__main__':
 for ix,(i,j,ds) in enumerate(samples()):
  ref,t=Study(0,'project').run(i,j,ds)
  for n in (4,8,16,32):
   case=Coupled(n,'unfiltered')
   for k in (1,0,-1,2,3)if n==32 else (1,):
    case.trace=0 if k==3 else .5
    case.strength=1 if k==3 else k
    row,v=case.run(i,j,ds)
    print(ix,n,k,*row,length(plus(v,t,-1))/length(t),*v,flush=True)
