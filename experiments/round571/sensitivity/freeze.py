import numpy as np
alpha=dict(mixed=.06283480315087643,pure=.06891577635174022,weak=.02497444254656638)
gradient=dict(mixed=.6821333715947315,pure=.6919698973935329,weak=.6736562690986282)
def pred(profile,v,neutral=1.,charged=1.,a=alpha):
 return np.sqrt((1-(v/charged)**2)/(1-v*v))*(1+a[profile]*(neutral/charged-1)*v*v/(charged**2-v*v))-1
if __name__=='__main__':
 for f in alpha:
  for c in [.92,.98,.99,.995,1.005,1.01,1.02,1.08]:
   v=.435
   print(f,c,'neutral,charged ppm',pred(f,v,c)*1e6,pred(f,v,1,c)*1e6)
