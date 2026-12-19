"""Recombine all folded plane-wave harmonics of two charged magnetic eigenvectors."""
from tensor import *
from cmath import exp
def vector(r,k,n):
 _,A=harper(r,k[0],k[1])
 return [sum(x*exp(-2j*pi*l*j/5) for j,x in enumerate(A[n]))/5 for l in range(5)]
def test(r,i,j,e,off):
 k=[.117,-.232,.053];w=[-.061,.196,.169]
 p=phase((5,r,e,False),k,4-i,1)
 q=phase((5,r,e,False),w,4-j,-1)
 if off:q[0]+=.037
 # q is already the negative frequency contribution. Its counter charge is -r.
 a=vector(r,k,i);b=vector(-r,w,j)
 assert abs(sum(abs(x)**2 for x in a)-.2)<1e-12
 data=[]
 for m in range(5):
  T=[[0j]*4 for _ in range(4)]
  for l in range(5):
   v=(m-l)%5
   X=p[:];Y=q[:]
   X[1]+=2*pi*l/5;Y[1]+=2*pi*v/5
   t=outer(derivative_j(r,e,X,Y))
   fold=(l+v-m)//5
   for mu in range(4):
    for nu in range(4):
     T[mu][nu]+=a[l]*b[v]*t[mu][nu]*(-1)**(fold*((mu==1)+(nu==1)))
  z=plus(p,q)
  z[1]+=2*pi*m/5
  u=cov(z)
  total=math.sqrt(sum(abs(x)**2 for row in T for x in row))
  divnorm=math.sqrt(sum(abs(x)**2 for x in div(u,T)))
  data.append(dict(m=m,magnitude=total,ratio=divnorm/(total*hypot(*u))))
 return dict(r=r,i=i,j=j,e=e,off=off,results=data)
def main():
 rows=[test(r,i,j,e,off) for r in [1,2] for i,j in [(4,4),(4,1),(0,0)] for e in [1,.25] for off in [False,True]]
 print('max on',max(z['ratio'] for x in rows if not x['off'] for z in x['results']))
 print('min off',min(z['ratio'] for x in rows if x['off'] for z in x['results']))
 Path('magnetic.json').write_text(json.dumps(rows,indent=1)+'\n')
if __name__=='__main__':main()
