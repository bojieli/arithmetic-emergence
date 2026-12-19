from deep import *
for n in [250,500,1000]:
    p=aligned(n)
    y=np.array([reduced(T[p,g]) for g in range(N)])
    np.savetxt(f'stiff{n}.txt',y)
    print('side min mean max err, neutral, max label gap, within sector W RMS, all max, compatibility',n,y[:,0].min(),y[:,0].mean(),y[:,0].max(),y[:,1].max(),np.sqrt(y[:,0].mean()),max(abs(np.sqrt(y[:,0])/target-1)),*np.array(fast(y[:,0]))[[3,9]],y[:,0].mean()-Harm,flush=True)
