from same import *
P=np.eye(N)[links[:,[0,2]]].mean(1)
A=np.linalg.pinv(np.eye(N)-P.T)
# For counts r, r-P.T r = ep_start−ep_end + (X−Y)^T V with |V|≤1
Q=np.eye(N)[links[:,0]]-np.eye(N)[links[:,2]]
cap=np.ptp(A,axis=1)+np.sum(abs(A@Q.T),axis=1)
R=H0=(c*c/T-1).T
cc=np.ptp(R@A,axis=1)+np.sum(abs(R@A@Q.T),axis=1)
print('uniform bounds',cap.min(),cap.max(),cc.min(),cc.max())
def test(initial,n=30000):
    r=initial.copy()
    p=0
    counts=np.zeros(N,int)
    v=np.zeros(n,int)
    cuts=[]
    peak=0
    dev=0
    for j in range(n):
        v[j]=p
        if p==0 and r[p]%4==0:
            cuts.append((j,r-r[0]))
        r[p]+=1
        p=links[p,2*pop(r[v[j]]-1)]
        if j%100==0:
            peak=max(peak,abs(r-initial-(j+1)/N).max())
    paths={}
    for j,z in cuts:
        if j<n//10:continue
        paths.setdefault(z.tobytes(),[]).append(j)
    best=max(paths.values(),key=len)
    return peak,len(paths),len(best),np.max(np.diff(best),initial=0),v
if __name__=='__main__':
    rng=np.random.default_rng(962)
    for k in [1,5,20,62,125]:
        for j in range(3):
            z=np.zeros(N,int);z[rng.choice(N,k,replace=False)]=1
            info=test(z)
            print(k,j,*info[:-1])
