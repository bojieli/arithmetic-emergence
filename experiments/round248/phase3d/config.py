from base import *
cases={'small':(520,1),'middle':(1040,2),'wide':(600,1),'fine':(1200,2)}
def trials():return [(1,r,j) for r in (1,2) for j in range(5)]+[(0,r,2) for r in (1,2)]
def clock(d,r):
 v=[1.]*5
 for i in range(400):
  q=[v[(j-1)%5]+v[(j+1)%5]+(4+2*cos(2*pi*r*j/5))*v[j] for j in range(5)]
  v=[x/q[0] for x in q]
 lam=K0*(8-q[0])/d**2
 a,b,u,z=1.,0.,0.,1.
 for t in range(4):
  f=2+.04*(fp(t)-lam)
  a,b,u,z=f*a-u,f*b-z,a,b
 th=acos((a+z)/2)
 return complex((cos(th)-a)/b,-sin(th)/b),th,v,lam
if __name__=='__main__':
 n,d=cases[sys.argv[1]]
 re,im,cell=prep(d)
 print(n,d)
 words=[len(trials()),re,im,*cell]
 for m,r,j in trials():
  z,th,v,lam=clock(d,r)
  words.extend([m,r,j,z.real,z.imag,*v])
 print(*words)
