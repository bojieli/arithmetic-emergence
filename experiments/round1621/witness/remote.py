from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(19201,5,388))
 u=a[:,4]
 row=json.loads(Path(name).read_text())['rows'][4]
 assert row['lam']==1
 q=u[:,5:9:2]+1j*u[:,6:9:2]
 v=u[:,9:13:2]+1j*u[:,10:13:2]
 r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 out=[]
 for site,z in [('core',(q-1j*v/mass)[8:-8]),('sensor',r[8:-8]-1j*velocity(r)/mass)]:
  p=np.unwrap(np.angle(z),axis=0)
  delta=p[4800:]-p[2400:-2400]
  assert delta.min()>0
  for span in [0,24,48]:
   m=2*span+1
   d=np.stack([np.convolve(x,np.ones(m)/m,mode='valid') for x in delta.T],axis=1)
   ratio=d[:,0]/d[:,1]
   i,j=int(ratio.argmin()),int(ratio.argmax())
   full=1e6*(1-np.sqrt(ratio[i]/ratio[j]))
   if not span:assert abs(full-row['bound' if site=='core' else 'remote'])<1e-6
   if anchors:i,j=anchors[site+str(span)]
   def bound(a,b):return 1e6*(1-np.sqrt(np.minimum(a/b,b/a)))
   aa=ratio[max(0,i-8):i+9];bb=ratio[max(0,j-8):j+9]
   valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
   out.append(dict(site=site,span=span,i=i,j=j,start0=1204+i/2,start1=1204+j/2,valid=valid,full=full,fixed=bound(ratio[i],ratio[j]),weak=bound(aa[:,None],bb[None,:]).min(),increments=d[[i,j]].tolist()))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
