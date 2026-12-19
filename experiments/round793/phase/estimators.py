from init import data,c
import numpy as np
from scipy.signal import butter,sosfiltfilt,hilbert
from pathlib import Path
ids,_=data('tour')
w,V=np.linalg.eigh((4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8)
V=V[:,abs(w-.1727457514)<1e-8]
def phase(z):
 return np.r_[0,np.cumsum(np.angle((z[1:]*z[:-1].conj()).sum(1)))]
def evaluate(f,band,pad):
 y=np.loadtxt(f)
 assert y.shape==(241,127) and np.array_equal(y[:,0],np.arange(241))
 z=y[:,2:]@V
 q=y[:,2:].reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
 def analytic(u):
  f=butter(4,np.array(band)/np.pi,btype='bandpass',output='sos')
  a=np.pad(u,((pad,pad),(0,0)),mode='reflect')
  return hilbert(sosfiltfilt(f,a,axis=0),axis=0)[pad:-pad]
 sig=analytic(z)
 re,im=analytic(q.real),analytic(q.imag)
 pos=np.sum(abs(re+1j*im)**2,axis=1);neg=np.sum(abs(re-1j*im)**2,axis=1)
 # A sinusoid obeys y(t+4)+y(t-4)=2 cos(4omega)y(t).
 out=[]
 for lo,hi in [(40,200),(60,180),(155,210)]:
  s=slice(lo,hi+1)
  vel,rate,raw=np.polyfit(y[s,0],np.column_stack([y[:,1],phase(sig),phase(q)])[s],1)[0]
  co=np.sum(z[s]*(z[lo-4:hi-3]+z[lo+4:hi+5]))/(2*np.sum(z[s]**2))
  out.append([vel,rate,np.arccos(co)/4,raw,pos[s].sum()/(pos[s]+neg[s]).sum()])
 return np.array(out)
