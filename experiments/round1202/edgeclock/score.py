from pathlib import Path
import csv,numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
g=np.sqrt(1.25)
def load(j,a,m,b,r):return np.load(f'data/h{j}_A{a}_{m}_{b}_{r}.npz')['q']
def phase(q):
 p=-np.unwrap(np.angle(q[:,1]+1j*q[:,2]))
 return p-p[0]
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def score(j,a,b,r):
 key=dict(h=2.**-j,A=a,mode=b,div=r)
 q,z=[load(j,a,m,b,r) for m in (0,1)]
 t=q[:,0];tau=t/g
 x,y=phase(q),phase(z)
 p=y-CubicSpline(t,x)(tau)
 ages=PchipInterpolator(x,t)(y)
 i,k=np.where(tau[None,:]-tau[:,None]>=20)
 w=((ages[k]-ages[i])/(tau[k]-tau[i])-1)*1e6
 l=np.argmax(abs(w))
 rates.append(dict(**key,phase=max(abs(p)),endpoint_phase=p[-1],end_age=ages[-1]-tau[-1],whole=(ages[-1]/tau[-1]-1)*1e6,worst=w[l],start=t[i[l]],end=t[k[l]],rms=np.sqrt(np.mean(w*w)),pairs=len(i),inv_sens=max(abs(ages-CubicSpline(x,t)(y)))))
 for m,S in enumerate([q,z]):
  Z=load(j,a,m,0,r);P=phase(S)
  amp=np.linalg.norm(S[:,1:3],axis=1)
  norms=np.loadtxt(f'data/h{j}_A{a}_{m}_{b}_{r}.txt') if b else [0.,0.,0.]
  fields.append(dict(**key,moving=m,amplitude_min=min(amp/amp[0]),step_min=min(np.diff(P)),step_max=max(np.diff(P)),cycles=P[-1]/(2*np.pi),energy=S[0,5],drift=max(abs(S[:,5]/S[0,5]-1)),local_min=min(S[:,6])/S[0,5],local_end=S[-1,6]/S[0,5],edge_max=max(S[:,9]),edge_energy=max((S[:,7]+S[:,8])/2)/S[0,5],phase_edge=max(abs(P-phase(Z))),x_norm=norms[0],v_norm=norms[1],g_norm=norms[2]))
 if b:
  q0,z0=[load(j,a,m,0,r) for m in (0,1)]
  a0=PchipInterpolator(phase(q0),t)(phase(z0))
  d=(ages-a0)*1e6
  delta=(d[k]-d[i])/(tau[k]-tau[i])
  shifts.append(dict(**key,phase_shift=max(abs(p-phase(z0)+CubicSpline(t,phase(q0))(tau))),age_shift=max(abs(d))/1e6,peak_change=delta[np.argmax(abs(delta))],rms_change=np.sqrt(np.mean(delta**2))))
rates=[];fields=[];shifts=[]
for path in sorted(Path('data').glob('h*_0_*_*.npz')):
 j,a,m,b,r=path.stem.split('_')
 score(int(j[1:]),a[1:],int(b),int(r))
save('clocks',rates);save('fields',fields);save('shifts',shifts)
