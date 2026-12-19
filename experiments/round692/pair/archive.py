import numpy as np
from scipy.optimize import minimize_scalar
for tag in ['bpair','equalpair','spair','bsel','buni']:
 y=np.loadtxt('../../round669/rotation/'+tag+'_1e-05_.05.txt')
 blocks=y[1:].reshape(100,200,-1)
 t=blocks[:,:,0].mean(1)
 print(tag)
 for l,r in [(4,7),(3,6),(5,7),(4,8)]:
    ix=(t>=l*1e6)&(t<r*1e6)
    for k in [10,8,4]:
        a=np.std(blocks[:,:,k],axis=1)
        z=np.polyfit(t[ix],np.log(a[ix]),1)
        print(l,r,k,'growth units 1e-6',z[0]*1e6,'initial final RMS',a[ix][0],a[ix][-1], 'scatter',np.std(np.log(a[ix])-np.polyval(z,t[ix])))
 if tag in ['bpair','spair']:
    for l in [1,3,4,5,6,7]:
        x=y[(y[:,0]>=l*1e6)&(y[:,0]<(l+1)*1e6),10]
        x=(x-x.mean())*np.hanning(len(x));u=np.arange(len(x))*500
        def val(w):return abs(x@np.exp(1j*u*w))
        f=np.argmax(abs(np.fft.rfft(x)))*2*np.pi/1.e6
        w=minimize_scalar(lambda f:-val(f),bounds=(f-.5e-5,f+.5e-5),method='bounded',options={'xatol':1.e-13}).x
        pred=.8111050866 if tag=='bpair' else .8128595785
        alias=abs((pred*500+np.pi)%(2*np.pi)-np.pi)/500
        print('aliased',l,w,'pred',alias,'inferred',round(pred*500/(2*np.pi))*2*np.pi/500+np.sign(np.sin(pred*500))*w,'amplitude',val(w)*4/len(x))
