from breath import *
def harm(ref,var,p,start=540,end=8640,verbose=False):
 z,r,ph=ref;y,b,d=var
 I=slice(start,end+1);tt=t[I];w=2*np.pi/p;tc=tt-tt.mean()
 omega=slope(tt,ph[I])
 A=np.stack([np.ones(len(tt)),tc,1e-4*tc**2,np.cos(w*tc),np.sin(w*tc),np.cos(2*w*tc),np.sin(2*w*tc)]).T
 ww=np.sqrt(np.hanning(len(tt)))
 W=np.linalg.pinv(A*ww[:,None])*ww
 def coeff(x):
  out=W@x[I]
  return out[3]-1j*out[4],out[1]
 R,dr=coeff(r);S,ds=coeff(b);C,m=coeff(ph);D,e=coeff(d)
 lag=1j*(S/R).imag*C
 total=S/R*C
 res=D-lag
 amp=D-total
 rate=e*1e6/omega
 if verbose:print('R S C D',R,S,C,D)
 return np.array([rate,(S/R).real,(S/R).imag,(D/C).real,(D/C).imag,abs(D)*1e6/omega,abs(res)/abs(D),abs(amp)/abs(D),abs(lag)/abs(D)])
if __name__=='__main__':
 for dt in [.125,.0625]:
  for tag,p in periods.items():
   ref,var=load(tag,dt)
   for start,end in [(540,8640),(540,4320),(4320,8640)]:
    print(dt,tag,start,end,np.round(harm(ref,var,p,start,end),5))
