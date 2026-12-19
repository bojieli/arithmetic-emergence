from operators import *
op=json.loads(Path('operators.json').read_text())
tau=json.loads(Path('previous.json').read_text())['threshold']
def profile(d,width,k=0):
 l=5*120*d;v=2*np.pi*np.arange(l//2+1)/120
 p=np.exp(-.5*(width*(v-k))**2)+np.exp(-.5*(width*(v+k))**2)
 p[1:-1]*=2
 v=v[p>1.e-17];p=p[p>1.e-17]
 K=K0/d**2
 return .16*(K*np.sin(.1*v/d)**2+(1+K0-K)*np.sin(.5*v/d)**2),p/p.sum()
def measure(z,d,K='band'):
 active=abs(z[:,0])>=.1*max(abs(z[:,0]))
 T=np.array(op[str(d)][K])
 if not active[0] or not any(active[1:]):return dict(state=0,score=None)
 y=z/np.where(active,z[:,0],1)[:,None]
 def loss(s):
  return max(max(abs(T[:,0]@y[j]-T[:,j if s==0 else 3-j]@y[0])) for j in (1,2) if active[j])
 m=float(min(loss(0),loss(1)))
 return dict(state=int(m<=.9*tau)-int(m>=1.1*tau),score=m)
def wave(d,tag,j,width,k=0,velocity=False):
 x,p=profile(d,width,k)
 h,z=spectrum(tag,d,j)
 h,idx=np.unique(h.round(15),return_inverse=True)
 z=np.bincount(idx,weights=z)
 B=(h[:,None]+x).ravel();q=(z[:,None]*p).ravel()
 n=160*d
 U=basis(B,n);out=U@q
 if not velocity:return out
 U[0]=0;U[1]=-1
 coef=temporal(np.arange(n))
 for i in range(1,n):U[i+1]=(coef[i]-B)*U[i]-U[i-1]
 return out,(U@q)*.15*.2/d
def records(d,tag):
 base,corr=[np.array(z) for z in zip(*[wave(d,tag,j,12,velocity=True) for j in (0,1,2)])]
 high=np.array([wave(d,tag,j,12,2.8) for j in (0,1,2)])
 narrow=np.array([wave(d,tag,j,6) for j in (0,1,2)])
 phase=np.exp(-2j*np.pi*np.arange(3)/5)[:,None]
 spread=np.fft.fft([.45,.12,.2,.17,.06])[:3,None]
 return dict(pure=base,high=high,spread=base*spread,neutral=base*np.array([1,0,0])[:,None],mix5=.95*base+.05*phase*narrow,mix25=.75*base+.25*phase*narrow,velocity=base+corr,wrong=base+phase*corr)
def score(d):
 ans={}
 for tag in tags:
  rec=records(d,tag)
  ans[tag]={key:measure(z,d) for key,z in rec.items()}
  ans[tag]['raw']=measure(rec['pure'],d,'raw')
 for key,v in ans[r['ref']].items():
  others=[q[key] for k,q in ans.items() if k!=r['ref']]
  print(d,key,v,'closest',min([q['score'] for q in others if q['score'] is not None] or [None]),'false',sum(q['state']>0 for q in others),'abstain',sum(q['state']==0 for q in others),flush=True)
 return ans
if __name__=='__main__':
 Path('linear.json').write_text(json.dumps({d:score(d) for d in (1,2,4,8)},indent=1))
