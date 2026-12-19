import numpy as np
a,b,c,d=np.loadtxt('../../round1357/long/carriers.txt').reshape(8,4,125)[3]
rows=[]
for t in np.arange(8)*np.pi/20:
 rows.extend([a,b,c*np.cos(t)+d*np.sin(t),d*np.cos(t)-c*np.sin(t)])
np.savetxt('carriers.txt',rows,fmt='%.17g')
