import numpy as np
from analyze import vector
def phase(run):
 d=np.fromfile(run+'.bin')
 d=d[:len(d)//103*103].reshape(-1,103)
 t=d[:,0]
 W=d[:,3:53:2]+1j*d[:,4:53:2]
 f=1-(abs(W.reshape(len(t),5,5).mean(axis=2))**2).mean(axis=1)/(abs(W)**2).mean(axis=1)
 F=np.r_[0,np.cumsum(f[1:]+f[:-1])]
 phi=vector(W)[1]
 train=(t>=3000)&(t<9000)
 pre=np.polyfit(t[train],phi[train],1)[0]
 return t,f,F,phi-pre*t
t,f,F,P=phase('base')
ii=(t>=12000)&(t<=20000)
x=F[ii]-F[ii][0]
y=P[ii]-P[ii][0]
coef=np.dot(x,y)/np.dot(x,x)
print('coefficient',coef)
for tag in ['base','half','dt','zero']:
 t,f,F,P=phase(tag)
 i=t>=20000
 if i.sum()<10:continue
 raw=P[i]-P[i][0]
 fixed=raw-coef*(F[i]-F[i][0])
 print(tag,'end',t[-1],'shape range',min(f[i]),max(f[i]),'raw max',max(abs(raw)),'adjusted max',max(abs(fixed)),'adjusted end',fixed[-1],'adjusted rate residual',np.polyfit(t[i],fixed,1)[0]/.394591845)
for tag in ['base','half','dt','zero']:
 t,f,F,P=phase(tag)
 pre=(t>=20000)&(t<25000)
 test=t>=25000
 if test.sum()<20:continue
 y=P-coef*F
 slope,intercept=np.polyfit(t[pre],y[pre],1)
 err=y[test]-(slope*t[test]+intercept)
 print('recal',tag,'max',max(abs(err)),'end',err[-1],'rate error',np.polyfit(t[test],err,1)[0]/.394591845)
 d=np.fromfile(tag+'.bin')
 d=d[:len(d)//103*103].reshape(-1,103)
 W=d[:,3:53:2]+1j*d[:,4:53:2]
 angular=np.unwrap(np.angle(W[:,0]))
 dyn=vector(W)[1]
 print('adaptive - y0 accumulated',tag,(dyn[-1]-dyn[0])-(angular[-1]-angular[0]))
