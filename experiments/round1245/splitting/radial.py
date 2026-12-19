from coupling import *
from scipy.linalg import solve_banded
def propagated(kind,h=.25,background=True,w=None,profile=None):
 r,A,G,U,ws=profiles(kind,h) if profile is None else profile
 if w is None:w=ws
 a=1-U if background else np.ones_like(U)
 bands=np.zeros((3,len(r)),complex)
 bands[0]=bands[2]=-B/h**2
 scale=4*w[0]*sum((r*A)**2)
 pieces={}
 for j,ev,P,g in terms():
  if j=='direct':
   value=g*sum((r*A*G)**2)/scale
  else:
   om=dict(static=0,sum=sum(w),diff=w[0]-w[1])[j]
   bands[1]=2*B/h**2+ev*a*a-om**2
   # Absorbing layer. Polynomial ramp and complex shift in outgoing direction
   if om*om>ev:
    bands[1]-=1j*.12*np.maximum(0,(r-r[-1]*.55)/(.45*r[-1]))**3
   src=r*a*(G**2 if j=='static' else A*G)
   recv=r*a*(A**2 if j=='static' else A*G)
   z=solve_banded((1,1),bands,src)
   value=g*(recv@z)/scale
  pieces[j]=pieces.get(j,0)+value
 return pieces
if __name__=='__main__':
 for kind in ['ground','gauss']:
  for h,b in [(.5,False),(.5,True),(.25,True)]:
   p=propagated(kind,h,b)
   print(kind,h,b,p,sum(p.values()),np.pi/2/abs(sum(p.values()).real))
