from finite import *
from pathlib import Path
import sys
sys.path.insert(0,'../../round1223/combined')
import dispersion as disp
S=disp.S
# The two branch and initial rotation convention here match R1223.
def check(W,foc,m=m1):
 t=np.arange(0,265.25,.25)
 k,w=roots_legendre(180); x,b=roots_legendre(30)
 h=np.hypot(c*k,m);F=np.exp(-.5*W**2*k*k)
 a=(h+m)*F;d=(h-m)*F
 V=(np.sqrt(b[:,None]*R/(2*np.pi))*np.exp(1j*R*np.outer(x,k)))[None,:,:]
 q=np.exp(-1j*np.outer(h,t-foc))
 amps=np.sum(abs((V*(vector(k,m,1)*(a*w))[:,None,:])@q + (V*(vector(k,m,-1)*(d*w))[:,None,:])@q.conj())**2,axis=(0,1))
 return np.min(amps)/np.sum(w*(a*a+d*d))
for W in range(16,22):
 print(W,[check(W,132.5,m) for m in [m1,mc]])
# Evaluate the full linear solution on a transformed slice. Initial tails overlap the incident pulse.
from inspect import getsource
exec(getsource(disp.calc).replace('def calc(t,r,h,n=256):','def calc(t,r,h,W,foc,n=128):').replace('T=t+D/c','T=t+D/c-foc').replace('12*k','W*k').replace('center=32*area(r)','center=np.interp(0,X,x)'))
with open('focus.csv','w') as f0:
 w=csv.writer(f0)
 w.writerow(['r','W','focus','t','xe','loc'])
 for W in (17,18,19):
  for r in (.8,1.,1.25):
   for t in (*range(0,256,8),256):
    xe,loc=calc(t,r,.5,W,132.5)
    w.writerow([r,W,132.5,t,xe,loc])
