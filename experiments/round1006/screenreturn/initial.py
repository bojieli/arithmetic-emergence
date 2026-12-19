from paired import *
for tag in ['../../round998/arithreturn/plus','plus']:
 def rec(base):
  a=np.loadtxt(base+'_p200_.04_960_2.txt').reshape(961,2,3,10)[:,0,1]
  return demod(a[:,3]/c,a[:,6])[0],a[:,6]
 x,p=rec('../../round998/arithreturn/rest');z,v=rec(tag);t=np.arange(961)
 s=CubicSpline(p,t,extrapolate=False)(v[880:])-t[880:]
 if np.isnan(s[-1]):s[-1]=(v[-1]-p[-1])/(p[-1]-p[-2])
 print(tag,(z-x)[[450,960]],np.polyfit(t[800:],(z-x)[800:],1)[0],s.mean()*1e6)
