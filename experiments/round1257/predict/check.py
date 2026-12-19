from generate import *
import csv
rows=[]
for f in sorted(Path('.').glob('resp*')):
 _,s,X,h=f.stem.split('_')
 h=float(h);s=float(s);X=int(X)
 sol=exact.equilibrium(X=X,scale=s)
 rr=h*np.arange(0,1600)
 a,b,u=exact.evaluate(sol,rr)
 W=exact.freq(sol)
 q=np.load(f)['y']
 t=q[:,0]
 for i,A in enumerate([a,b]):
  v=rr*A
  active=v[1:-1]>1e-8
  d=W[i]**2+.95*np.diff(v,2)[active]/(h*h*v[1:-1][active])-exact.m2[i]*(1-u[1:-1][active])**2
  err=.02*(q[:,[3,7][i]]-shift(t))
  z=err[1024:]
  P=abs(np.fft.rfft((z-z.mean())*np.hanning(len(z)),n=131072))
  k=1+np.argmax(P[1:])
  per=.5*131072/k
  rows.append(dict(scale=s,X=X,h=h,i=i,last=rr[1:-1][active][-1],maxdef=max(abs(d)),argmax=rr[1:-1][active][np.argmax(abs(d))],half=per/2,band=1/(t[-1]-512)))
with open('checks.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
