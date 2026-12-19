from predict import *
folder=Path('../../round1219/wave/data')
def prior(r,a,h=.125):
 tau,bg=transform(r)
 if a:
  zr,zm=[np.load(folder/f'{h}_4_{a}_{j}.npz')['q'] for j in [1,r]]
  qR=zr[:,[7,11]]+1j*zr[:,[8,12]]
  qM=zm[:,[7,11]]+1j*zm[:,[8,12]]
 else:
  root=Path('../../round1220/null/data')
  def load(j):
   z=np.load(root/f'{round(-np.log2(h))}_{j}_1_4_12_0.npz')['hist'][:,0,:4]
   return z[:,::2]+1j*z[:,1::2]
  qR=load(1);qM=load(r)
  # Exact transfer function for the longer stationary linear lattice.
  kr=np.fft.fftfreq(round(1280/h),h)*2*np.pi
  kr=kr[abs(kr)<10/12];w=np.sqrt(2*np.pi)*12/1280*np.exp(-.5*(12*kr)**2)
  t0=np.arange(1409)/4;dt=h/4
  r0=[]
  for j in [1,2]:
   m=mass(j);m2=m*m+4*B*np.sin(.5*h*kr)**2/h**2
   z=np.ones_like(kr)+0j;p=-1j*m*z
   c1=1/(2-np.cbrt(2))
   for s in [c1,1-2*c1,c1]:
    p-=.5*s*dt*z*m2;z+=s*dt*p;p-=.5*s*dt*z*m2
   th=np.arccos(z.real)
   r0.append((np.cos(t0[:,None]*th/dt)+1j*np.sin(t0[:,None]*th/dt)*(z.imag/np.sin(th)))@w)
  assert abs(np.array(r0).T[:1025]-qR).max()<1e-8
  qR=np.array(r0).T
 A=np.array([PchipInterpolator(p,np.arange(len(p))/4)(q) for p,q in zip(phase(qR).T,phase(qM).T)]).T
 if not a:return A-tau[:,None]
 return A-tau[:,None],zm[:,14]-bg,CubicSpline(zr[:,0],zr[:,14]-1)(tau)
def analysis():
 rows=[];modes=[];corrections=[]
 for r in ratios[1:]:
  floor=prior(r,0)
  for a in [1,.0625]:
   data,dm,dr=prior(r,a)
   tau,E,em,er=predict(3,4,r,a)
   _,C,_,_=predict(2,4,r,a)
   _,D,_,_=predict(2,8,r,a)
   modes.append(dict(r=r,A=a,moving=max(abs(dm)),moving_pred=max(abs(em)),moving_res=max(abs(dm-em)),rest=max(abs(dr)),rest_pred=max(abs(er)),rest_res=max(abs(dr-er)),max_age_err=max(abs(data-E['all']).ravel())))
   for start in [184,0]:
    sets={'actual':data,'predict':E['all'],'floor':floor,'residual':data-E['all'],'residual_less_floor':data-E['all']-floor,'charged_missed':data-E['mean']-floor,'mean_missed':data-E['no_mean']-floor,'grid':C['all']-E['all'],'timestep':C['all']-D['all']}
    for k,w in sets.items():rows.append(dict(r=r,A=a,start=start,case=k,**stat(r,start,w)))
    for k,x in E.items():
     if k=='raw':continue
     z=stat(r,start,x)
     corrections.append(dict(r=r,A=a,start=start,term=k,**z))
 save('comparison',rows);save('neutral',modes);save('terms',corrections)
if __name__=='__main__':analysis()
