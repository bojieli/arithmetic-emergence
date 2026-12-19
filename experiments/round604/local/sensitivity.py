from archive import *
# Jacobian in physical coordinates (D, gain, four inputs). Hold integer start fixed.
m=Model()
for tag,M in subsets.items():
    samples=[]
    for x,t,L,R,g,D in archive():
        def series(D,g,L,R):
            T=np.einsum('i,itjk->tjk',m.weights(D),m.T[:,t:t+len(x)])
            return g*(T@features((L+R)/2,(R-L)/2))@M.T
        q=[D,g,L,R]
        v=series(*q)
        err=x@M.T-v
        J=[]
        for i,delta in [(0,1e-3),(1,1e-5),(2,1e-4),(2,1e-4j),(3,1e-4),(3,1e-4j)]:
            a=q.copy();a[i]+=delta
            b=q.copy();b[i]-=delta
            J.append(((series(*a)-series(*b))/(2*abs(delta))).ravel())
        K=np.stack(J).T
        scale=np.linalg.norm(K,axis=0)
        cond=np.linalg.cond(K/scale)
        sd=np.linalg.norm(np.linalg.pinv(K),axis=1)
        samples.append([cond,np.std(err),np.max(sd[2:])*1e-7])
    print(tag,'scaled Jacobian condition, waveform mismatch SD, largest input coordinate sd at 1e-7',np.median(samples,axis=0),np.max(samples,axis=0))
