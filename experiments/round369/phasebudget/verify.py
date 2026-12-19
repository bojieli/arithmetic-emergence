from budget import *
rng=np.random.default_rng(369772)
raw=rng.uniform(-.8,.8,size=(16,4,56,5))
f=sum(force(raw).values())
a=raw[:,:,0,:];t=np.tanh(a)
grad=f/np.exp(t+.5*t*t)
def energy(x):
    B=np.zeros_like(x)
    b=[73920,13860,0,-9240,-2464,0,2016,264,-231]
    for axis in range(3):
        for r,mul in enumerate(b):
            index=2+axis*18+r*2
            B+=.5*mul/(8*78125)*((x-raw[:,:,index])**2+(x-raw[:,:,index+1])**2)
        u=2+axis*18+4
        p=raw[:,:,u];m=raw[:,:,u+1]
        pp=raw[:,:,u+6];mm=raw[:,:,u+7]
        for l,c,r in [(mm,m,x),(m,x,p),(x,p,pp)]:
            B+=.5*np.exp(.5*np.tanh(4*np.tanh(c)))*((r-c)**2/25+(2*c-r-l)**2/300)
    return B
h=1.e-5
d=(energy(a+h)-energy(a-h))/(2*h)
print('finite derivative',np.max(abs(d-grad)),np.max(abs(grad)))
assert np.max(abs(d-grad))<1.e-8
h=1.e-6
err=(canonical(a+h)-canonical(a-h))/(2*h)-np.exp(-t-.5*t*t)
print('canonical derivative',np.max(abs(err)))
