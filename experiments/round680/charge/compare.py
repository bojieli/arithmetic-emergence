import numpy as np
for name in ['inward','expanded']:
 d=np.fromfile(name+'.bin').reshape(-1,2,801)
 t=np.arange(len(d))*.25
 r=np.arange(801)
 y=d[:,1,:]
 gamma=.5*np.maximum(0,(r-400)/400)**3
 # Integrate damping by parts in the exact retarded convolution, depending only on shell histories
 for R in [60,120,180]:
    i=np.arange(0,len(t),8)
    lo=np.maximum(0,i[:,None]-4*(r+R))
    hi=np.maximum(0,i[:,None]-4*abs(r-R))
    adj=-.5*np.trapezoid(gamma*(y[hi,r]-y[lo,r]),axis=1)
    early=t[i]<680;late=~early
    print(name,R,'sponge scalar contribution over 680–1500 mean, rms, min, max, implied m shift',adj[late].mean(),np.sqrt(np.mean(adj[late]**2)),adj[late].min(),adj[late].max(),-adj[late].mean()/(4*np.pi*R))
