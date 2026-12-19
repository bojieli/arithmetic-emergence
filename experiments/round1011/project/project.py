import numpy as np
q=np.load('../../round998/arithreturn/walk.npz')
M=(4*np.eye(125)-sum(np.eye(125)[i] for i in q['ids'][:,1:].T))/8
chi=np.load('../../round1003/screen/chi.npy')
L=len(chi);j=L//2;h=.04
B=q['T'][q['v'][67500-j:67501+j]]
for name,x in [('screen',chi),('project',chi-chi.mean(1,keepdims=True))]:
    x1=np.roll(x,-1,0)-x
    F=B*(1+x1)
    R=(np.roll(F,1,0)-F)+h*h*(x@M)
    print(name,'max mean χ, RMS bond fluct, RMS residual, RMS charged residual, total cell functional, weighted strain penalty',abs(x.mean(1)).max(),F.mean(1).std(),np.mean(R*R)**.5,np.mean((R-R.mean(1,keepdims=True))**2)**.5,np.mean(F*(1+x1)+h*h*x*(x@M)),np.mean(B)*np.mean(x1.mean(1)**2))
