from harmonic import *
for dt in [.125,.0625]:
 for tag,p in periods.items():
  ref,var=load(tag,dt)
  z,r,ph=ref
  print(tag,dt,'interval carrier_ppm breathing_phase_only breathing_phase_plus_gain variable_phase_plus_gain injection_of_2')
  u=spectral(ref,var,p)[0]
  w=u[0];b=2*np.pi/p
  dg,dp=harm(ref,var,p)[1:3]
  carrier=z*np.exp(-1j*w*t)
  H=np.hanning(T+1)
  c0=H@carrier/H.sum()
  side=carrier-c0
  # derivative of the demodulated isolated trajectory at lag zero
  dside=CubicSpline(t,side)(t,1)
  u=np.exp(-1j*b*t)
  sig=env=lambda a:smooth((a-a.mean())*u,p*.4)
  gain=env(var[1])/env(r)
  tests=[dp*dside/b,dp*dside/b+dg*side,gain.imag*dside/b+gain.real*side,2e-6j*w*t*carrier]
  for l,h in [(540,8640),(540,4320),(4320,8640),(1000,8100)]:
   I=slice(l,h+1)
   def shift(v):
    o,s=spec(t[I],z[I],v[I],w,b*.3)
    return s/o*1e6
   print(l,h,np.round([shift(var[0])]+[shift(v*np.exp(1j*w*t)) for v in tests],6))
