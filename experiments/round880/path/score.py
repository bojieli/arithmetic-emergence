from law import *
from pathlib import Path
import csv
root=Path('../..')
radii=[28,36,42]
def paths(path,tag,q,T=720):
 return root/path/f'{tag}_{q}200_.04_{T}_2'
def raw(p,T=720):
 a=np.loadtxt(str(p)+'.txt').reshape(T+1,2,3,10)[:,0]
 assert np.all(a[:,:,2]==radii) and np.all(a[:,:,0]==np.arange(T+1)[:,None])
 return a
def phase(p,ref):
 x=np.load(str(p)+'.npy').reshape(-1,2,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 p=np.vstack([np.zeros(2),np.cumsum(np.angle(np.sum(x[:-1].conj()*x[1:],axis=-1)),axis=0)])
 assert np.max(abs(p[:,1]-ref[:,1,6]))<1e-8
 return p[:,0]
def reference(q):
 p=paths('round862/reference','isolated',q,724)
 a=raw(p,724)
 check=raw(paths('round791/uniform','uniform',q))
 assert np.max(abs(a[:721,:,6]-check[:,:,6]))<1e-7
 return a,phase(p,a)
def read(case,sign,q):
 i=0 if sign==1 else 2
 p=paths(*profiles[case][i:i+2],q)
 a=raw(p)
 if q=='w':
  f=terms(case,sign,t)[0];b=a[:,1,7]
  print('probe',case,sign,'max err ppm, area',np.max(abs(b-f))*1e6,np.trapezoid(b,t))
  return
 ref,fp=reference(q)
 def age(x,y):
  g=CubicSpline(x,np.arange(725),extrapolate=False)(y)-t
  assert np.isfinite(g).all()
  return g
 X=a[:,:,3].T-ref[:721,:,3].T
 A=np.array([age(ref[:,i,6],a[:,i,6]) for i in range(3)])
 F=age(fp,phase(p,a)) if Path(str(p)+'.npy').exists() else np.full(len(t),np.nan)
 return X,A,F
def parity(pair,s):
 u,v=pair
 return dict(plus=u,minus=v,odd=(u-v)/2,even=(u+v)/2)[s]
def slopes(x,i):
 z=t[i:]-np.mean(t[i:])
 return z@x[i:]/(z@z)
def rms(z):return np.mean(z*z)**.5
def stat(case,s,receiver,radius,name,v):
 start=150 if case=='return' else 270
 plate=345 if case=='return' else 360
 return dict(case=case,sign=s,receiver=receiver,radius=radius,quantity=name,
  plate=v[plate],peak=max(abs(v)),final=v[-1],late=v[540:].mean(),
  slope540=slopes(v,540),slope600=slopes(v,600),rms_transit=rms(v[start:540]),rms_late=rms(v[540:]),rms600=rms(v[600:]))
def process(case):
 both=[1,-1]
 for sign in both:
  try:read(case,sign,'w')
  except FileNotFoundError:print('empty absent',case,sign)
 eyes={q:[read(case,sign,q) for sign in both] for q in ['l','m']}
 p=[point(case,i) for i in both]
 x,a=map(np.array,list(zip(*p))[:2])
 entries=[];series={}
 for j,radius in enumerate(radii):
  rows={}
  for q,key in [('l','W'),('m','M')]:
   X=np.array([z[0][j] for z in eyes[q]])
   A=np.array([z[1][j] for z in eyes[q]])
   F=np.array([z[2] for z in eyes[q]])
   B=np.array([terms(case,sign,t)[1] for sign in both])
   data={'x':X,'age':A,'pred_x':x,'pred_age':a,'dx':X-x,'da':A-a,'identity':A+X/c,'motion_age':-X/c}
   for width in [1,11,31]:
    f,k=np.array([imposed(case,sign,xx,width) for sign,xx in zip(both,X)]).transpose(1,0,2)
    data.update({f'field{width}':f-B,f'kinetic{width}':k,f'path{width}':f+k,f'excess{width}':A-f-k})
   if j==1:data.update(fixed=F,axisdiff=A-F)
   rows[key]=data
  rows['M-W']={k:rows['M'][k]-v for k,v in rows['W'].items()}
  for s in ['odd','even','plus','minus']:
   for key,data in rows.items():
    for name,y in data.items():
     v=parity(y,s)
     entries.append(stat(case,s,key,radius,name,v))
     if j==1:series[f'{s}_{key}_{name}']=v
 np.savez_compressed(case+'.npz',**series)
 print('case receiver sign | predicted x age | mean observed x age | mean x err,age err,age err after path in micros | late age and x rates in micros | rms x transit /late')
 for key in ['W','M','M-W']:
  for s in ['plus','minus','odd','even']:
   y=lambda k:series[f'{s}_{key}_{k}']
   m=lambda k:y(k)[540:].mean()
   print(case,key,s,*np.round([m(k) for k in ['pred_x','pred_age','x','age']],8),*np.round([m(k)*1e6 for k in ['dx','da','excess1']],2),*np.round([slopes(y(k),540)*1e6 for k in ['age','x']],4),*np.round([rms(y('dx')[i:j])*1e6 for i,j in [(150 if case=='return' else 270,540),(540,None)]],2))
 return entries
if __name__=='__main__':
 entries=[]
 for case in profiles:
  try:entries+=process(case)
  except FileNotFoundError as e:print('pending',case,e)
 with open('score.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=entries[0].keys());w.writeheader();w.writerows(entries)
