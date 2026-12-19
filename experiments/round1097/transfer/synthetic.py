"""Quantify the finite-window bias of separate Hann peaks with a noiseless pair."""
from score import *
from contextlib import redirect_stdout
import io
for n in [55000,110000,220000]:
 t=2*np.arange(n)
 errors=[]
 for phase in np.arange(4)*np.pi/2:
  x=np.cos(t[:,None]*target[0])*shape(0)+.5*np.cos(t[:,None]*target[1]+phase)*shape(1)
  with redirect_stdout(io.StringIO()):pair=spectral(x)
  error=np.r_[pair-target,2*np.pi/np.diff(pair)[0]/T-1]
  errors.append(abs(error))
  print('window',n*2,'relative phase',phase,'line errors and relative beat bias',error)
 print('maxima',np.max(errors,axis=0))
