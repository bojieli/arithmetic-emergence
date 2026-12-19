import numpy as np
cases={'long':[(120,930,.87)],'reversed':[(154,213,-.93),(495,521,.76)],'train':[(111,139,.91),(316,281,.77),(598,203,-.88),(860,260,.93)]}
def field(t,key,integral=False):
 y=0
 for a,d,w in cases[key]:
  x=np.clip((t-a)/d,0,1)
  y=y+w*(d*(x/2-np.sin(2*np.pi*x)/(4*np.pi)) if integral else np.sin(np.pi*x)**2)
 return y
