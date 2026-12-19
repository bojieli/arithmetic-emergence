import sys
sys.path.insert(0,'../../round344/full')
from graph import *
def build(L,file,r=1,dt=1.,energy=False):
 # x=5a+j, y,w ordinary. After DFT on a, absorb Bloch phase in projector.
 out=array('d')
 outV=array("d")
 for k in range(L//5):
  x=tau*k/L
  for j in range(L):
   y=tau*j/L
   labels,V=xy(r,corrected(x),corrected(y))
   V=[[b*exp(1j*x*a) for a,b in enumerate(v)]for v in V]
   for m in range(L):
    w=tau*m/L
    t=[core.shape(max(0.,law(common((x,y,w))+core.K*(v+2-2*corrected(w).real))))[1]for v in labels]
    for d in R:
     for a in R:outV.extend((V[d][a].real,-V[d][a].imag))
    for val in [[exp(-1j*z*dt)for z in t],t if energy else [exp(-2*(1-cos(z)))for z in t]]:
     for a,b in product(R,R):
      g=sum(val[d]*V[d][a]*V[d][b].conjugate()for d in R)
      out.extend((g.real,g.imag))
 with open(file,'wb')as f:out.tofile(f)
 with open(file+".V","wb")as f:outV.tofile(f)
if __name__=='__main__':build(int(sys.argv[1]),sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1,float(sys.argv[4]) if len(sys.argv)>4 else 1.,len(sys.argv)>5)
