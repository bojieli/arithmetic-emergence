from score import *
def measure(a,mode,start,end):
 j=int(mode['mode']);vec=mode['x'][4+j]
 z=mode['z']
 at=a[start:end]
 phi=np.unwrap(np.angle(at[:,1]+1j*at[:,2]))
 w=np.polyfit(at[:,0],phi,1)[0]
 target=z.imag-j*w
 Y=np.fft.fft(at[:,10:].reshape(-1,25,5),axis=-1)[:,:,2*j%5]/5
 weights=np.hanning(len(at));weights/=weights.sum()
 v=Y@vec.conj()
 def vector(f):return (weights*np.exp(-1j*f*at[:,0]))@Y
 def objective(f):return -abs((weights*np.exp(-1j*f*at[:,0]))@v)
 # Search ±0.00030. The neighboring .02182 line may contaminate a short window.
 f=minimize_scalar(objective,bounds=(target-.00030,target+.00030),method='bounded',options={'xatol':1e-11}).x
 U=vector(f);peak=abs(U@vec.conj())
 return target,f,f+j*w,peak,peak/np.linalg.norm(U)
def run(tag):
 a,_=load(tag)
 print(tag,'Omega target ffit Omega_fit amp cosine approx_onsetM')
 for suffix in ['0_0.02131','0_0.01187','0_0.15994','0_0.02182','0_0.012045']:
    mode=np.load('../../round662/engineered/basis_weak_1_0.05_'+suffix+'.npz')
    gamma=mode['z'].real
    for p,q in [(2000,20000),(2000,11000),(11000,20000)]:
        res=measure(a,mode,p,q)
        coeff=res[3]
        coarse=np.log1p(.01*11.1054*2*gamma/(mode['power'].sum()*coeff*coeff))/(2*gamma*1e6)
        print(suffix,p,q,*['%.8g'%x for x in (*res,coarse)])
if __name__=='__main__':
 import sys
 for tag in (sys.argv[1:] or ['weak','zero','coarse','archive','common']):run(tag)
