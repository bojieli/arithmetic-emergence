import glob,numpy as np
for f in sorted(glob.glob('*_1e*.txt')):
 t,x,u,c,v=np.loadtxt(f).T
 base=c[(t>=1000)&(t<=5000)].mean()
 y=np.convolve(c,np.ones(20)/20,mode='valid')/base
 print(f,t[-1],round(max(x)/x[0],3),next(iter(t[x>=100*x[0]]),None),round(y[-1],6),next(iter(t[19:][(t[19:]>=5000)&(abs(y-1)>.1)]),None))
