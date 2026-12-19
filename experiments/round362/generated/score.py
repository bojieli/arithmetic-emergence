from run import *
from ast import literal_eval
import json
def energy(u):
 q,p=u[:,0],u[:,1];total=p*p+(q-np.roll(q,1,axis=2))**2
 for x in range(5):
  z=q[:,:,x,:];total[:,:,x,:]+=(z-np.roll(z,x,axis=-1))**2
 for s,w in [(1,.96),(4,.12),(5,.04),(6,-.08)]:
  total+=w*(q-np.roll(q,s,axis=1))**2
 return total.mean(axis=(2,3)).sum(axis=1)/2
def calc(c,X):
 d,N,a=c['d'],c['N'],c['a']
 ix=np.arange(N)-N//2;M=mode(*c['p'])[0]
 plus,minus,S,free,flip=X
 times=np.arange(25)*8
 A=energy(S)[0]
 q=S[:,0].mean(axis=(2,3))
 center=N//2+d
 gradient=(q[:,center+1]-q[:,center-1])/2
 signal=q[:,center]
 def field(Y):return Y[:,1]+1j*M*Y[:,0]
 def observables(Y,F,r=48):
  mask=(abs(ix-d)<=r)
  x=ix[mask]-d
  Y=Y[:,mask].reshape(25,len(x),-1);F=F[:,mask].reshape(25,len(x),-1)
  overlap=Y*F.conj()
  def centroid(u):
   w=(abs(u)**2).sum(axis=2)
   return (w@x)/w.sum(axis=1)
  return np.angle(overlap.sum(axis=(1,2)))/M,centroid(Y)-centroid(F)
 def response(Y):
  v=a*np.tanh(S[:,0]);fac=np.exp(v)
  return (Y[:,1]+1j*M*Y[:,0])/fac**.5
 odd=plus-minus;isol=free-flip
 phase,pos=observables(response(odd),field(isol))
 simple,plain=observables(field(odd),field(isol))
 small,xsmall=observables(response(odd),field(isol),32)
 large,xlarge=observables(response(odd),field(isol),70)
 diff,xone=observables(response(plus-S),field(free))
 raw,_=observables(field(plus),field(free))
 direct,_=observables(field(plus),field(isol))
 def adj(T):
  z=field(T);return z-np.roll(z,1,axis=-1)
 local,lpos=observables(adj(plus),adj(free))
 C=adj(plus)[:,center];B=adj(free)[:,center];x,z=np.unravel_index(np.argmax(abs(B[0])),B[0].shape)
 one=np.angle(C[:,x,z]*B[:,x,z].conj())/M
 contamination=np.max(abs(adj(S)[:,center]))/abs(B[0,x,z])
 err=max(float(np.max(abs(energy(y)/energy(y)[0]-1)))for y in X)
 out=dict(source_energy=float(A),M=float(M),en_error=err,contamination=float(contamination),field_bound=float(np.max(abs(plus[:,0]))))
 out['trace']=[list(map(float,v))for v in zip(times,signal,gradient,phase,pos,plain,diff,xone,raw,direct,small,xsmall,large,xlarge,simple,local,lpos,one)]
 return out
if __name__=='__main__':
 jobs=literal_eval(Path('jobs.txt').read_text());allres={}
 for key,w in plans().items():
  c=config(**w)
  files=['u'+str(jobs[j])+'.npy'for j in ids(c)]
  assert all(Path(f).exists()for f in files)
  z=calc(c,[np.load(f) for f in files]);allres[key]=z
  assert z["source_energy"]>0
  row=np.array(z['trace']);A=z['source_energy'];goal=-A*((192-96)**2-(144-96)**2)/4
  sig=row[-1]-row[-7]
  print(key,*['%.7g'%x for x in (A,z['en_error'],z['field_bound'],goal,row[3,3],row[-1,1],np.mean(row[-7:,2])*2/A,*list(sig[3:]/goal))])
 Path('data.json').write_text(json.dumps(allres,indent=2))
