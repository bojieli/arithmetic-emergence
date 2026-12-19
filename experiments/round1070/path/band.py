from full import *
def inspect(n,q,e=.008,j=1,w=45):
 t,y,h,x,b,use,ramp=signals(n,q,e,j)
 v=savgol_filter(x,w,4,deriv=1)
 A=integ((1+b)*np.sqrt(1-v*v)-1,initial=0)
 E=np.c_[y-A,y-A+.046*h]*100/max(abs(A[use]))
 Z=E[use,1]
 f=np.fft.rfftfreq(len(Z))*2*np.pi
 Y=abs(np.fft.rfft(Z))**2
 i=np.argmax(Y[1:])+1
 vals=[np.mean(E[use]**2,0)**.5]
 for m in [4,8,16,32,64]:
  D=np.r_[[[0.,0.]],E.cumsum(0)]
  idx=np.flatnonzero(use)
  v=(D[idx+1]-D[idx+1-m])/m
  vals.append(np.mean(v*v,0)**.5)
 print(n,q,e,'peak',round(f[i],4),'fraction >.55',round(Y[f>.55].sum()/Y.sum(),3),'rms',np.array(vals).T.round(3))
 return np.array(vals)
if __name__=='__main__':
 for n in [945,947,970,1062,1066]:
  for e in ([.008,.004] if n in (945,947) else [.008]):
   for q in 'lmp':
    try:inspect(n,q,e)
    except FileNotFoundError:pass
