import sys
sys.path.insert(0,'../../round916/async')
from strict import *
def wave(x):
    return (x.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5))
def zeta(x):
    z=wave(x)
    return z@z[0].conj()
def inspect():
    for k in 'lm':
        x=samples('isolated',k)[:721,0]
        z=zeta(x);u=np.unwrap(np.angle(z));p=abs(z)
        q=np.gradient(u)
        for i in (0,250,450):
            f=slice(i,i+200)
            w=np.polyfit(t[f],u[f],1)[0]
            for v in [u[f]-t[f]*w, q[f]*p[f]**2, x[f].mean(1),p[f],q[f]]:
                r=v-v.mean();sp=abs(np.fft.rfft(r))/len(r);idx=np.argsort(sp)[-5:]
                print(k,i,'avg',round(v.mean(),6),'std',round(v.std(),6),'spectrum',idx,np.round(sp[idx],6))
if __name__=='__main__':inspect()
