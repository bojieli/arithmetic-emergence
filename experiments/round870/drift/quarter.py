from harmonic import *
for dt in [.125,.0625]:
 for tag,p in periods.items():
  q=np.load(root/f'nl_{tag}_2.0_{dt}_4320.npz')
  ph=q['phase']
  I=slice(540,4321)
  b=2*np.pi/p
  w=slope(t[I],ph[0,I])
  H=np.hanning(len(t[I]))
  def freq(x):
   o=w;z=np.exp(1j*x[I]);u=t[I]-t[I].mean()
   for _ in range(6):
    F=np.exp(-1j*u*o)*H
    v=F@z;p=(F*(-1j*u))@z;r=(F*(-u*u))@z
    o-=(p*v.conj()).real/((r*v.conj()).real+abs(p)**2)
   return o
  r=np.array([freq(x) for x in ph])
  odd=(r[1::2]-r[2::2])/2/r[0]*1e6/np.array([1,.25])
  even=((r[1::2]+r[2::2])/2/r[0]-1)*1e6/np.array([1,.25])**2
  print(tag,dt,'odd full quarter, even full quarter',np.round([*odd,*even],5))
