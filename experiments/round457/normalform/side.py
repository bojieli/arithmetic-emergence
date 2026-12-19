import numpy as np
def response(s,h,E,w,J,Y,u,W0,r):
    if h>.13:return
    Om=np.sqrt(E)
    g=abs(s)*np.sqrt(h*2*np.pi/(5*Om))/J
    delta=2*w-Om
    k0=min(np.roots([16*g*g,-(16*g*g*J+delta**2),4*g*g*J*J]))
    def at(K):
        a=u*np.sqrt((J-2*K)/(2*J))
        phi=np.arccos(np.clip(delta*np.sqrt(K)/(2*g*(J-2*K)),0,1))
        b=np.sign(s)*np.exp(1j*phi)*W0[:,0,None]*W[:,3][None,:]/r[:,None]*np.sqrt(K/(8*np.pi*h*Om/5))
        F={0:Y,1:a,2:b,-1:a,-2:np.conj(b)}
        actions=[]
        for n in [3,4,5,6]:
            S=sum(F[i]*((F[j]*F[n-i-j])@M(2*(n-i)))/2 for i in F for j in F if n-i-j in F)
            f=S@np.linalg.inv((n*w)**2*np.eye(5)-M(2*n))
            actions.append(8*np.pi*h/5*n*w*np.sum(np.abs(f*r[:,None])**2))
        return np.array(actions)
    print('w',w,'at K0',at(0),'at max K',at(k0),'pred I/Q',*[round(2*(at(k)-at(0)).sum()/k,7) for k in [1e-5,k0/2,k0]])
exec(open('freeze.py').read().split('        print(profile')[0] + """        response(s[0],h,e[0],d['w'], d['w']*4*pi*h*np.sum(u*u*r[:,None]**2)/5,Y,u,W0,r)""")
for p in ['1.0','1.2']:
    for lam in [.05,.25,1]:
        a,b=[np.load(f's{p}_{l}.npz') for l in [lam,-lam]]
        t=a['t']
        def phasor(x):
            return np.fft.rfft((x-x.mean())*np.hanning(len(t)),131072)
        q=phasor((a['Q']+b['Q'])/2)
        i=phasor((a['I']+b['I'])/2)/lam**2
        k=abs(q).argmax()
        print(p,lam,'even I/Q/λ²',i[k]/q[k])
