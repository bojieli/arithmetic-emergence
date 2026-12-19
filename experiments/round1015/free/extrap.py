from score import *
C=.7186501259134437
h=.04
chi=np.load('../../round1003/screen/chi.npy',mmap_mode='r').mean(1)
n=len(chi)//2-2500
diff=np.diff(chi)
N=min(n,len(chi)-1-n)
f=diff[n:n+N]-diff[n-N:n][::-1]
x=(np.arange(N)+.5)*h
def grad(z):
    a=0
    for tau,w in [(240,1),(450,-2),(660,1)]:
        y=np.clip(.5+(abs(z)/c-tau)/120,0,1)
        a+=-.004*w*30/120/c*y*y*(1-y)**2
    return a
def calc(t):
    d=C*t
    j=np.searchsorted(x,d)
    z=2*x[:j]-d
    y=grad(d)*(1+c/C)+grad(z)*(1-c/C*np.sign(z))
    return -.25*h*np.dot(f[:j],y)
t=np.arange(961);z=np.array([calc(t0) for t0 in t])
# extra direct scalar contribution from R1003
X=h*np.gradient(np.array([-.004*np.sign(u)*sum(w*(s:=np.clip(.5+(abs(u)/c-tau)/120,0,1))**3*(10+s*(-15+6*s)) for tau,w in [(240,1),(450,-2),(660,1)])for u in h*(np.arange(len(chi))-n)]))/h*chi
xx=h*(np.arange(len(chi))-n)
V=np.gradient(c*np.sign(xx)*grad(xx))*chi
prim=cum(V,xx,initial=0)
z2=.5*(np.interp(t*C,xx,X)+np.interp(-t*C,xx,X))+.5/C*(np.interp(t*C,xx,prim)-np.interp(-t*C,xx,prim))
for root,p in [('996/neutral',z),('1003/screen',z+z2),('1011/project',z)]:
    a,b=[np.fromfile('../../round'+root+'/998'+s+'.dat').reshape(961,13,125) for s in ['plus','minus']]
    m=.5*(a[:,5]-b[:,5]).mean(1)
    print(root,'whole RMS rel',np.linalg.norm(m-p)/np.linalg.norm(m))
    for j in range(760,881,40):
        l=slice(j,j+81)
        sample=lambda y:1e6*np.mean(cum(y,initial=0)[l])
        print(j,sample(p),sample(m),sample(p-m))
