from run import *
def decode(I):
 J=cmath.sqrt(I)
 scores=[]
 for p in range(5):
  z=cmath.exp(1j*delta*p)
  # Orthogonal projection onto the unbounded real line z − r conjugate(z).
  choices=[]
  for s in (-1,1):
   v=(z-s*J)*z
   choices.append((abs(v.imag),v.real))
  scores.append((*min(choices),p))
 q=sorted(scores)
 return q[0][2],q[1][0]-q[0][0],q[0][1]
def evaluate(i,L,q):
 d=array('d',Path(str(i)+'.bin').read_bytes())
 out=[]
 for a in range(5):
  for b in range(5):
   j=4*((a+1)*6+b+1)+2
   arr=d[j*L:(j+1)*L]
   x,y=[2/L*sum(v*cmath.exp(-2j*pi*k*n/L)for n,v in enumerate(arr))for k in (1,2)]
   I=-x*x*y.conjugate()/abs(y)**3
   pred,gap,r=decode(I)
   out.append([pred==q*a*b%5,gap,a,b,pred,r])
 return out
if __name__=='__main__':
 for i,(L,q,e,g) in enumerate(cases()):
  rows=evaluate(i,L,q)
  print(i,L,q,e,g,sum(a[0] for a in rows),round(min(a[1]for a in rows),5),[(a,b,pred,round(r,3))for ok,_,a,b,pred,r in rows if not ok][:3])
