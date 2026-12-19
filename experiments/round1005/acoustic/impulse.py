from cell import *
a0=np.where(v==0)[0][::4]
bits=np.array([1-j.bit_count()%2 for j in range(len(a0))])
cuts=a0[np.flatnonzero((bits[:-2]==0)&(bits[1:-1]==1))+2]
def calc(name,n,h,j0,pairs=4):
 i=np.searchsorted(cuts,n)-1
 l,r=cuts[[i-pairs,i+pairs]]
 b=T[v[l:r]].T.copy();x0,A,B=pp(b)
 val,defect,steps,x=solve(b,h,x0)
 ratio=c/np.sqrt(H+val)
 factor=.5*ratio*(1+ratio)
 m=np.tile(x.mean(axis=0),3)
 # integral of incoming velocity over right half before any propagation
 j=np.arange(round(400/h))
 z=h*j
 u=np.clip((z/c-225)/150,0,1)
 orig=-.004*(30/150)*u*u*(1-u)**2
 # Each offset permutes the stiffness vector, so the primitive has zero label mean pointwise.
 assert np.max(abs(np.mean(H/T-1,axis=1)))<1e-14
 vel=h*np.sum(orig)
 assert abs(vel+.004*c)<1e-9
 q=np.fromfile(f'../../round996/neutral/{name}lin.dat').reshape(721,13,125)
 time=np.trapezoid(q[:681].mean(2),axis=0)
 print(name,pairs,l,r,r-l,'speed',np.sqrt(H+val),'vel',vel,'ratio',factor)
 for k,s in enumerate([1,2,4,8]):
  delta=round(s/h)
  ix=n-l+r-l
  g=1+h*(8*(m[ix+delta]-m[ix-delta])-(m[ix+2*delta]-m[ix-2*delta]))/(12*s)
  meas=-c*(8*(time[6+k]-time[4-k])-(time[7+k]-time[3-k]))/(12*s)/.008
  print(name,pairs,s,'pred/obs localfactor, error ppm',factor*g,meas,g,1e6*(factor*g-meas))
if __name__=='__main__':
 for p in [1,2,4]:
  for args in [('969',32500,.04,35000),('990',65000,.04,67500),('985',65000,.02,70000)]:
   calc(*args,pairs=p)
