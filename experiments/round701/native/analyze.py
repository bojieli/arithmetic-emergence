import numpy as np,sys
from pathlib import Path
sys.path.insert(0,'../../round669/rotation')
from laws import block
from scipy.fft import ifft
const=4*np.pi/125
def archive(tag):
 d=np.loadtxt('../../round669/rotation/'+tag+'_1e-05_.05.txt')
 a=d[1:].reshape(100,200,-1)
 V=a[:,:,10].var(axis=1)
 E=a[:,:,7].mean(axis=1)
 print(tag,'archive start end E150 loss observed predicted(b) gamma(Vrms)')
 for s,e in [(2,12),(12,22),(22,32),(32,42),(42,52),(52,99)]:
    pred=3.466e-6*(V[s:e].sum()+.5*(V[e]-V[s]))*1.e5
    obs=E[s]-E[e]
    print(s,e,*['%.6g'%z for z in [4*np.pi*obs,4*np.pi*pred,np.polyfit(np.arange(s,e+1)*1e5,.5*np.log(V[s:e+1]),1)[0]]])
 return d
def spec(tag,s,e,hann=True,save=False):
 a=np.memmap(tag+'.raw',mode='r',dtype='f',shape=(e,125,2,3))[s:e]
 n=e-s
 w=np.hanning(n) if hann else np.ones(n)
 w/=np.sqrt((w*w).mean())
 f=np.fft.fftfreq(n)*2*np.pi
 top=[]
 if save: file=open('%s_%d_%d.txt'%(tag,s,e),'w')
 for z in range(3):
    l,Q=np.linalg.eigh(block('n',z))
    U=(np.repeat(Q,5,axis=0)*np.exp(2j*np.pi*z*np.arange(125)[:,None]/5)/np.sqrt(5)).conj()
    b=np.round(np.sqrt(abs(l)),6)
    for m in np.unique(b):
        c=U[:,b==m]
        def trans(i,j):return ifft((a[:,:,i,j]@c)*w[:,None],axis=0,norm='backward')
        factor=const*(2 if z else 1)
        core=factor*(abs(trans(0,0))**2).sum(1)
        v=trans(1,1)
        g=trans(1,2)
        P=-factor*(v.conj()*g).sum(1).real
        om=2*np.sin(.05*f)/.1
        k=np.sqrt(np.maximum(0.,om**2-m*m))
        pred=factor*(abs(v)**2).sum(1)*k/(abs(np.sin(.1*f)/.1)+1.e-18)
        def peak(d):return f[d.argmax()]
        top.append((P.sum(),z,m,peak(P),pred.sum(),peak(core),core.sum(),P[abs(abs(f)-.814)<.02].sum(),P[abs(abs(f)-.407)<.02].sum()))
        if save:
            for j in np.flatnonzero((abs(P)>1e-12)|(core>1e-11)):
                print(z,m,'%.10f %.9g %.9g %.9g'%(f[j],P[j],pred[j],core[j]),file=file)
 print(tag,s,e,hann,'total',sum(x[0] for x in top))
 print('P z mass peak Pout fcore core P2 P1')
 for row in sorted(top,reverse=True):
    if abs(row[0])>1e-10 or row[6]>1e-5:print(*['%.7g'%x for x in row])
if __name__=='__main__':
 for tag in ['npair','nsel']:
    d=archive(tag)
    e=np.loadtxt(tag+'.txt')
    for t in range(10000,100001,10000):
        print('E150',t,e[t,6],d[t//500,7]*4*np.pi)
    spec(tag,50000,100000,save=True)
    spec(tag,50000,100000,False)
    for t in [10000,30000,50000,70000]:spec(tag,t,t+20000)
