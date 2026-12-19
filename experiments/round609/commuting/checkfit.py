import numpy as np,glob
from scipy.signal import butter,sosfiltfilt
from scipy.optimize import least_squares
for p in sorted(glob.glob('check*solo*.txt')):
 a=np.loadtxt(p,skiprows=1);t=a[:,0]
 z=(a[:,-2]+1j*a[:,-1])/(a[:,8]+1j*a[:,9])
 w=butter(4,[.60,.95],btype='bandpass',fs=2*np.pi,output='sos')
 y=sosfiltfilt(w,z)
 for l,h in [(400,1000),(500,1100),(300,900)]:
  i=(t>=l)&(t<=h)
  rate=np.polyfit(t[i],np.log(abs(y[i])),1)[0]
  freq=np.polyfit(t[i],np.unwrap(np.angle(y[i])),1)[0]
  print(p,l,'slope',rate,freq)
