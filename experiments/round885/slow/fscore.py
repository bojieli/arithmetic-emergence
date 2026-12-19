from score import *
def peak(t,z,p,w):
 u=t-t.mean()
 for i in range(8):
  wk=np.hanning(len(u))*np.exp(-1j*w*u)
  F=wk@z;G=(-1j*u*wk)@z;K=(-u*u*wk)@z
  w-=(G*F.conj()).real/((K*F.conj()).real+abs(G)**2)
 return w
def score(tag,s,h=4.,dt=.125):
 T=int(5900+180*s);p=periods[tag]
 path=list(Path('.').glob(f'{tag}_{s}_{h}_{dt}_*.npz'))[0]
 q=np.load(path)
 I=slice(T-5510,T-109);t=np.arange(T+1)[I]
 X=q['z'][I];ph=q['phase'][I];d=q['dphase'][I];R=q['r'][I]
 y=q['dz'][I];om=slope(t,ph)
 omega=peak(t,X,p,om)
 ref=spec(t,X,y,om,2*np.pi/p*.3)[1]*1e6/omega
 baseline=coef(t,d*1e6/om,p)
 out=[ref,*[baseline[0]-2820*baseline[1],abs(baseline[2])]]
 g=[]
 for sig in [1.,-1.]:
  z=np.load(f'finite/{tag}_{s}_{h}_{dt}_{T}_{sig}.npz')
  U=z['z'][I];fc=peak(t,U,p,om)
  dr=z['phase'][I]-ph
  a,b,c,e=coef(t,dr*1e6/om,p)
  g.append(np.array([(fc/omega-1)*1e6,a-2820*b,c],complex))
 for v in [g[0],(g[0]-g[1])/2,(g[0]+g[1])/2]:
  out.extend([v[0].real,v[1].real,abs(v[2])])
 return out
if __name__=='__main__':
 print('tag scale | peak_ppm phase_end_microtime ring_microtime | linear original odd even')
 for tag in periods:
  for s in (1.,8.,32.,64.):
   try:v=score(tag,s)
   except FileNotFoundError:continue
   print(tag,s,*np.round(v,5))
