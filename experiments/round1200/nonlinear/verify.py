import numpy as np
from pathlib import Path
import subprocess
N=96;B=.95; h=2*np.pi/N; A=.1;k=.5915727113446468
# Assemble the full right-hop graph, without reducing the fields or spatial edge variables.
import scipy.sparse as sp
D=sp.lil_matrix((250,125))
labels=[]
for i in range(125):
 x,y,z=i//25,i//5%5,i%5;labels.append((x+y)%5)
 for b,j in enumerate([25*((x+1)%5)+y*5+z,25*x+5*((y+1)%5)+(z+x)%5]):
  D[b*125+i,i]=-1/np.sqrt(8);D[b*125+i,j]=1/np.sqrt(8)
D=D.tocsr()
phi=np.cos(4*np.pi*np.array(labels)/5)
mu=np.linalg.norm(D@phi)**2/(phi@phi)
j=np.arange(N)-N//3
q=j/np.sqrt(N);amp=np.sin(h/2)/h
om=2*np.sqrt(3*B)*np.sin(h/2)
for r in [.5,.8]:
 d=12*np.sin(k/2)**2;tr=r*r+(B+mu*amp*amp)*d
 w=np.sqrt(.5*(tr+np.sqrt(tr**2-4*B*d*r*r)))
 f=A*np.where(abs(q)<3,np.exp(-q*q/2)*np.cos(np.pi*q/6)**2,0)*np.exp(1j*k*j)
 Y=(amp*r*(np.exp(1j*k)-1)/(w*w-r*r))*f
 U=np.outer(f.real,phi);V=w*np.outer(f.imag,phi)
 z=r*np.outer(Y.real,D@phi);p=w*np.outer(Y.imag,D@phi)
 n=int(np.ceil(2/(.1*h)));dt=1/(n*h)
 def state(i):
  a=(1.5+.5*np.sin(h*j-om*i*dt))[:,None]
  X=a+h*U;diff=(np.roll(X,-1,axis=0)-X)/h
  feature=(D@(X**2).T).T/2
  edge=z+(D@(diff**2).T).T/2
  return a,X,diff,feature,edge
 def energy(i):
  a,X,diff,feature,edge=state(i)
  dg=diff-(np.roll(a,-1,axis=0)-a)/h
  E=(V**2+3*B*dg**2).sum(1)+3*(edge**2+p**2).sum(1)+(feature**2).sum(1)
  return E.sum(),(E@j)*h/np.sqrt(3)/E.sum()
 e0,x0=energy(0)
 for i in range(n+1):
  a,X,diff,feature,edge=state(i)
  flux=diff*(B+(D.T@edge.T).T)
  acc=3*(flux-np.roll(flux,1,axis=0))-h*X*(D.T@feature.T).T+om**2*(a-1.5)/h
  delta=dt*(.5 if i in [0,n] else 1)
  V+=delta*acc;p-=delta*r*edge
  if i<n:U+=dt*V;z+=dt*r*p
 e1,x1=energy(n)
 out=subprocess.check_output(['./solve',str(N),'2',str(r),str(A)])
 pred=np.fromstring(out.decode(),sep=' ')[4:6]
 err=max(abs(pred-[x1-x0,e1/e0]))
 print('r',r,'all labels',x1-x0,e1/e0,'absolute error',err)
 assert err<1e-9
