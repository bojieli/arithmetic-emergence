from score import *
sys.path.insert(0,'../../round815/disorder')
from ensemble import Vblocks,M,operator
q=Vblocks[1]
mu=q[:,0]@M@q[:,0]
p=q.T@v/np.sqrt(125)
assert abs(p@p-1)<1e-10
d0=np.load('media.npz')['media'].reshape(-1,125,125)
d1=np.load('alt.npz')['media'].reshape(-1,2,125)
cx=np.genfromtxt('exact.csv',names=True,delimiter=',')['c0']
def one(j,t):
    if j<8 or 40<=j<48:t=t[:1]
    if 32<=j<40:t=t[:5]
    if len(t)==1:
        k=q.T@(t[0,:,None]*q);n=qx=None;c0=np.sqrt(t.mean())
    else:
        k=operator(t,.02,mu,q)
        c0=operator(t,.02,0,Vblocks[0])[0,0]**.5
    if j<48:assert abs(cx[j]-c0)<1e-8
    val,r=np.linalg.eigh(k)
    w=(r.T@p)**2; speed=np.sqrt(val)
    d=speed/c0-1
    return [j,c0,np.sqrt(w@val),min(speed),max(speed),max(abs(d)),np.sqrt(w@(d*d)),w@d,w[abs(d)>.05].sum()]
print('id,c0,launchRMS,min,max,worstGap,effectiveGap,signedGap,wtAbove5')
for j,t in enumerate(list(d0)+list(d1)):
    print(*one(j,t),sep=',',flush=True)
