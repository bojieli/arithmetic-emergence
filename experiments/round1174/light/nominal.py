import numpy as np,sys
from receiver import V,scan,t,PchipInterpolator
def load(folder,tag):
 d=np.load(folder+'/compact/'+tag+'.npz')
 f=np.load(folder+'/compact/'+tag+'-modes.npz')['nominal']
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 A=.009208151015845567
 q=f[:,0]+1j*f[:,1];p=f[:,2]+1j*f[:,3]
 chi=-4*(q.conj()*p).imag/m/A**2/np.exp(-100/4900)
 step=np.angle(q[:-1]/q[1:]);ratio=abs(f[:,5]+1j*f[:,6])/abs(q)
 print(tag,'late E100',np.median(d['energies'][60:,1])/d['total'],'total',d['total'],'min amplitude',min(abs(q[2000:]))/abs(q[0]),'step',min(step),max(step))
 print(tag,'median chirality, hits',np.median(chi[6000::100]),sum(chi[6000::100]>.1),'k2/k1 median, max',np.median(ratio[6000:]),max(ratio[6000:]))
 phase=-np.unwrap(np.angle(q));phase-=phase[0]
 return phase
if __name__=='__main__':
 p=load('../../round1159/space','rest');q=load('.','axial')
 tau=t*np.sqrt(1-V*V);a=PchipInterpolator(p,t,extrapolate=False)(q)
 slope=lambda x:(t[2000:]-5000)@x[2000:]
 print('matched slope',(slope(q)/slope(np.interp(tau,t,p))-1)*1e6,'whole',((a[-1]-a[2000])/(tau[-1]-tau[2000])-1)*1e6)
 for gap in [1000,3000]:print(gap,scan(a,tau,gap))
