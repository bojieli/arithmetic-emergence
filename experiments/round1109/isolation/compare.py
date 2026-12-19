from correction import *
def rms(a):return np.mean(a*a)**.5
def compare(k,mode,tag,h):
 a=wave(cases[k][tag]);b=wave(cases['isolated'][tag]);y=a['mean']-b['mean'];x=delta(mode,tag,h)
 z=a['phase']-b['phase'];w=scalar(mode,tag,h)
 sel=slice(2000,None)
 def score(u,v):
  d=(u-v)[sel]
  return np.array([np.corrcoef(u[sel],v[sel])[0,1],rms(u[sel]),rms(d),rms(d)/rms(u[sel])])
 def first(q,eps):
  return np.where(abs(q)>eps)[0][0] if (abs(q)>eps).any() else -1
 print('scalar/phase',k,tag,h,'corr/RMS/error/fraction',score(y,x),score(z,w),'first 1e−8/1e−5 scalar measured',[first(y,e) for e in [1e-8,1e-5]],'predicted',[first(x,e) for e in [1e-8,1e-5]])
def corrected(k,mode,tag,h):
 r=wave(cases[k][0])['phase']-scalar(mode,0,h)
 z=wave(cases[k][tag])['phase']-scalar(mode,tag,h)
 res=inverse(r,z)
 actual=inverse(wave(cases['isolated'][0])['phase'],wave(cases['isolated'][tag])['phase'])
 delta=res-actual
 print('corrected',k,tag,h,'slope ppm',1e6*(fit(z)/fit(r)/s-1),'max interval ppm',windows(res)[:4],'max difference at any interval ppm',windows(tau+delta)[:4])
def specific(k,tag):
 r=wave(cases[k][0]);z=wave(cases[k][tag])
 age=inverse(r['phase'],z['phase'])
 crit=windows(age)
 i,j=crit[1:3]
 def ppm(q):return 1e6*((q[j]-q[i])/(tau[j]-tau[i])-1)
 B=wave(cases['isolated'][0]);C=wave(cases['isolated'][tag])
 isolated=inverse(B['phase'],C['phase'])
 # Calculate what would remain if just the rest or moving leg changed.
 rest=inverse(r['phase'],C['phase'])
 mov=inverse(B['phase'],z['phase'])
 # forward prediction by adding independent scalar boundary response to the isolated phases
 mode=list(cases).index(k)+1
 correction=inverse(B['phase']+scalar(mode,0),C['phase']+scalar(mode,tag))
 print(k,tag,'critical window',i,j,'observed',ppm(age),'isolated',ppm(isolated),'rest increment',ppm(rest)-ppm(isolated),'moving increment',ppm(mov)-ppm(isolated),'model total',ppm(correction))
if __name__=='__main__':
 np.set_printoptions(precision=8)
 for k,mode in [('primary',1),('symmetric',2),('wider',3)]:
  for tag in [0,1,2]:
   print('grid',k,tag,'max abs',np.max(abs(delta(mode,tag,4)-delta(mode,tag,8))))
   if not (local/'matched.npz').exists():continue
   for h in [8,4]:
    compare(k,mode,tag,h)
    if tag:corrected(k,mode,tag,h)
   if tag:specific(k,tag)
