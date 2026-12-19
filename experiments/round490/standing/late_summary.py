import numpy as np,glob
for f in sorted(glob.glob('data/neutral*.npz')):
    y=np.load(f)['y'];t,D=y[:,0],y[:,1]
    w=y[t>=t[-1]-2000]
    q=w[:,7:12].sum(0)
    print(f,t[-1], '100x,10^4x,unity',*[t[D>v][0] if any(D>v) else '-' for v in [100*D[0],1e4*D[0],1]],'max',round(max(D),7),'late fractions',np.round(w[:,4:7].mean(0)/18.242752486263,5),'post 2000 min E50',round(y[t>2000,4].min()/18.242752486263,5),'k0,k2',np.round([q[0]/sum(q),sum(q[2:4])/sum(q)],5))
