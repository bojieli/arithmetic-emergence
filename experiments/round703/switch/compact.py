from score import *
def values(d,i,dt,mode):
 wc,om=d[f'w{i}'];v=d[f'z{i}'];c=v[0]
 action=5*np.linalg.norm(c[4:52])**2*np.sin((2*wc-om)*dt)/dt
 frac=abs(c[mode])**2/np.linalg.norm(c[:3])**2
 g=[];eps=[]
 for j in (52,76):
  sums=[]
  for k in (0,1):
   w=-(om+k*wc);M=k*.41562693778
   p=v[k+1,j+4*k:j+(24 if k else 4)].reshape(-1,4).T
   F=sum(np.imag(np.vdot(p[u],p[vv]))*wt for u,vv,wt in [(1,2,4/3),(0,2,-1/12),(1,3,-1/12)])
   sums.append(-F/(2*action))
   # Correct for the leading 1/r shift of the local mass
   Q=.56513349 if wc<.413 else .37556081
   mu=M*(1-Q/(280.5 if j==52 else 360.5))
   a=(2*np.sin(w*dt/2)/dt)**2-mu**2
   a=2*a/(1+np.sqrt(1+a/3))
   q=-2*np.arcsin(np.sqrt(a)/2)
   e=np.exp(1j*q*np.arange(4))
   z=np.linalg.lstsq(np.stack([e,e.conj()],axis=1),p,rcond=None)[0]
   eps.append(np.linalg.norm(z[1])/np.linalg.norm(z[0]))
  g.extend(sums)
 return np.r_[g,eps,frac,action]
def report():
 print('case dt g0 g1 sum fraction_g0 relative_error radii_relative_diff subwindow_diff in0 in1 projected_purity')
 ensemble={}
 for p in sorted(Path('.').glob('??[12]_*.npz')):
  key,dt=p.stem.split('_');dt=float(dt)
  d=np.load(p);window=d['windows']
  assert tuple(window[0])==(100000,300000)
  mode=int(key[-1]);Y=np.stack([values(d,i,dt,mode) for i in range(len(window))])
  y=Y[0]
  g0,g1=y[:2];g=g0+g1;ensemble[dt,key]=g
  print(key,dt,*['%.8g'%q for q in [g0,g1,g,g0/g,g/targets[key][-1]-1,(y[2]+y[3])/g-1,max(abs(Y[1:3,:2].sum(1)/g-1)),max(y[4:8:2]),max(y[5:8:2]),y[8]]])
 for dt in [.05,.025]:
  if (dt,'hi2') in ensemble:print(dt,'lo1/lo2',ensemble[dt,'lo1']/ensemble[dt,'lo2'],'hi2/hi1',ensemble[dt,'hi2']/ensemble[dt,'hi1'])
if __name__=='__main__':report()
