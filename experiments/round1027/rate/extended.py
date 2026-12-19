from fitrate import *
def cases(name):
 for q in ('lp' if name=='joint' else 'lmp'):
  t=np.arange(1081 if name=='plane' else 2185)
  if name=='step':
   a=np.load(f'../../round1002/restore/loaded_{q}_0.0625.npz')['0.0']
   z=np.load(q+'.npz')
   p,m=z['1'],z['-1']
   b=E*np.sin(np.pi*np.clip((t-240)/560,0,1))**6
  if name=='joint':
   f=Path('../../round1008/joint')
   z=np.load(f/f'loaded_{q}_0.0625.npz')
   a,p,m=[z[s] for s in ['0.0','1.0','-1.0']]
   b=E*np.load(f/'drive.npz')['b'][t]
  if name=='plane':
   def get(path): return np.load(f'../../round{path}_{q}200_.04_1080_2.npy')[:,0]
   a=get(('863/third' if q=='p' else '860/memory')+'/isolated')
   p,m=[get('938/triple/'+k) for k in ['pair','inverse']]
   b=target('s1',t)
  for s,x in [(1,p),(-1,m)]:yield q,s,a,x,b*s
def score(name,sched):
 c=np.load('coef.npy')
 vals=[]
 for q,s,a,x,b in cases(name):
  ix=indices(len(a),sched,1027)
  cal=np.vstack([a,np.load("extra_"+q+".npy")]) if name=="step" else a
  y,H,t=record(cal,x,b,ix)
  beta=c['lmp'.index(q)]
  cor=H[:,:len(beta)]@beta
  assert np.min(np.diff(y-cor))>0
  n=len(ix)//2
  yp,hp,_=record(cal,x[:ix[n]],b,ix[:n])
  assert np.max(abs(hp-H[:n]))<1e-9
  z=1e6*np.column_stack([t,t-cor])
  late=(ix>=len(a)-89)&(ix<len(a)-8)
  v=np.r_[(z*z).mean(0)**.5,z[late].mean(0),np.abs(z).max(0)]
  print(name,sched,q,s,v.round(2))
  vals.append(v)
 a=np.array(vals)
 r=np.sqrt((a[:,:2]**2).mean(0))
 l=abs(a[:,2:4]).mean(0)
 print('summary',name,sched,r.round(2),l.round(2),r[1]<.5*r[0],l[1]<.5*l[0])
if __name__=='__main__':
 for n in ['step','joint','plane']:
  for sched in ['dense','random']:score(n,sched)
