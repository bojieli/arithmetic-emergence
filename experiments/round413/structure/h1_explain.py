# Why the linear rule stops being optimal: per-harmonic thresholds (r/k) m_k for the linear rule and for the certified better rule.
import numpy as np
def levels(f):
    n=len(f);r=n//2;x=np.arange(n);f=np.array(f);out=[]
    for k in range(1,r+1):
        lo=9
        for j in range(n):
            H=np.zeros((n,n));H[x,x]=4-2*np.cos(2*np.pi*(j+k*f)/n);H[x,(x+1)%n]-=1;H[x,(x-1)%n]-=1
            lo=min(lo,np.linalg.eigvalsh(H)[0]/8)
        out.append(r/k*np.sqrt(lo))
    return np.array(out)
print('linear rule: g_lin(n) and binding harmonic k (flux k/n)')
for n in range(3,48,2):
    l=levels(list(range(n)));k=l.argmin()+1
    print('  n=%2d g_lin=%.6f binding k=%d flux=%.4f  second smallest (r/k)m_k=%.4f'%(n,l.min(),k,k/n,np.sort(l)[min(1,len(l)-1)]))
f17=[0,1,2,5,6,3,4,7,8,9,12,13,10,11,14,15,16]
a=levels(list(range(17)));b=levels(f17)
print('n=17 (r/k) m_k, k=1..8')
print('  linear :',np.round(a,6))
print('  better :',np.round(b,6))
# bottom of the uniform-flux Harper spectrum on the infinite lattice versus flux (band edge over all Bloch momenta)
def bottom(p,q,nk=24):
    lo=9
    for kx in np.linspace(0,2*np.pi/q,nk,endpoint=False):
        for ky in np.linspace(0,2*np.pi,nk,endpoint=False):
            H=np.zeros((q,q),complex)
            for x in range(q):
                H[x,x]=4-2*np.cos(ky+2*np.pi*p*x/q)
                H[x,(x+1)%q]-=np.exp(1j*kx);H[(x+1)%q,x]-=np.exp(-1j*kx)
            lo=min(lo,np.linalg.eigvalsh(H)[0])
    return lo
print('infinite-lattice bottom of the magnetic Laplacian (4 - top of Hofstadter spectrum) versus uniform flux p/q:')
for p,q in [(1,5),(1,4),(1,3),(3,8),(5,13),(2,5),(5,12),(3,7),(4,9),(5,11),(6,13),(8,17),(1,2)]:
    print('  %d/%d = %.4f : %.5f'%(p,q,p/q,bottom(p,q)))
