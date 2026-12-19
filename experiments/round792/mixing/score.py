import numpy as np
from scipy.signal import hilbert,sosfiltfilt,butter
from init import data,c
def phase(z):
 return np.r_[0,np.cumsum(np.angle((z[1:]*z[:-1].conj()).sum(1)))]
def score(law,mode,bounds,pad):
 x=np.loadtxt(f'{law}_{mode}_.04_1_240.txt')
 t=x[:,0];y=x[:,2:]
 assert x.shape==(241,127) and np.array_equal(t,np.arange(241))
 ids,_=data(law)
 m=(4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8
 w,V=np.linalg.eigh(m)
 V=V[:,abs(w-.1727457514)<1e-8];assert V.shape[1]==14
 z=y.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
 a=np.loadtxt(('../../round787/motion/weak/' if law=='tour' else '../../round744/moving/')+f'tour_{mode}_.04_1_240.txt')
 print(law,mode,'replay',np.max(abs(phase(z)-a[:,4])),np.max(abs(x[:,1]-a[:,1])))
 assert np.max(abs(phase(z)-a[:,4]))<1e-6
 def analytic(u):
  q=np.pad(u,((pad,pad),(0,0)),mode='reflect')
  filt=butter(4,np.array(bounds)/np.pi,btype='bandpass',output='sos')
  return hilbert(sosfiltfilt(filt,q,axis=0),axis=0)[pad:-pad]
 block=analytic(y@V)
 re,im=analytic(z.real),analytic(z.imag)
 pos=np.sum(abs(re+1j*im)**2,1)
 neg=np.sum(abs(re-1j*im)**2,1)
 power=np.sum(abs(block)**2,1)
 result=[]
 for lo,hi in [(30,80),(90,140),(155,210),(40,200),(60,180)]:
  idx=slice(lo,hi+1)
  speed,raw,rate=np.polyfit(t[idx],np.array([x[:,1],phase(z),phase(block)]).T[idx],1)[0]
  row=[speed,raw,rate,pos[idx].sum()/(pos[idx]+neg[idx]).sum(),power[idx].mean()/power[30:81].mean()]
  result.append(row)
  print(lo,hi,'v raw block positiveFraction powerRatio',np.round(row,7))
 return np.array(result)
for law in ['tour','balanced']:
 for bounds,pad in [([.23,.55],96),([.18,.63],128),([.25,.50],80)]:
  print(law,bounds,pad)
  b,r=[score(law,mode,bounds,pad) for mode in ['boost','rest']]
  pred=np.sqrt(1-(b[:,0,None]/[c,.739785923])**2)
  ratio=b[:,2]/r[:,2]
  print('ratio errors common XY',np.round(np.column_stack([ratio,ratio[:,None]-pred]),7))
