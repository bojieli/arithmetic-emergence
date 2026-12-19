from solve import *
data=json.loads(Path('refined.json').read_text())[2]
assert data['h']==.0625 and data['z']==0
def rec(tag,coeff,end,N):
 x=np.arange(1,N)*(96./N);k=np.arange(1,N)*np.pi/96
 W=k*dst(x*profile(x,.0625,coeff,end)[0],type=1)/N
 m,p=masses(tag)
 L,i=np.unique((m*m).round(12),return_inverse=True)
 w=np.bincount(i,weights=p)
 items=[('offset',d) for d in (0.,.001,.01,.05,.1)]+[('mean',d) for d in (.01,.05,.1)]
 out=np.zeros((len(items),len(times)))
 for e,f in zip(L,w):
  if f<1.e-14:continue
  freq=np.sqrt(e+(c*k)**2)
  for j,(name,d) in enumerate(items):
   z=W if name=='offset' else W*np.sinc(d*freq/np.pi)
   for l,t in enumerate(times):
    out[j,l]+=f*np.dot(np.cos((t+(d if name=='offset' else 0))*freq),z)
 return out,items
out={}
for N in [131072,262144]:
 p,items=rec('01234',data['positive'],50.,N)
 q,_=rec('01034',data['negative'],data['end'],N)
 out[N]={f'{name}/{d}':(a-b).tolist() for (name,d),a,b in zip(items,p,q)}
 for key,w in out[N].items():print(N,key,max(abs(x) for x in w),w[-1])
Path('held.json').write_text(json.dumps(out,indent=1))
