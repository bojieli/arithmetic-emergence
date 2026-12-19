from cross import *
def filters(t):
 ids=np.arange(1,9)*((len(t)-1)//8)
 ker=[kernel(ref,j) for j in range(3)]
 def affine(u):return .2*ker[0](u)+.4*(ker[1](u)+ker[2](u))
 A=matrix(t,ids,ker[0]);B=matrix(t,ids,affine)
 E=np.eye(len(t))[ids]
 for key,row in [('trap',[1]),('simpson',[2/3,4/3]),('boole',[28/45,64/45,24/45,64/45])]:
  w=np.resize(row,len(t))
  yield key,E+(A-E)*w,E+(B-E)*w
def channels(q):
 return np.array([[.2,.4,.4]]+[[.2,.4*math.cos(i*2*math.pi/5),.4*math.cos(i*4*math.pi/5)] for i in (1,2)])@q
def check(z,A,B,gain):
 H=A-B;y=H@z[0];M=(B@z[1:].T)*gain
 x,_,rank,s=np.linalg.lstsq(M[:4],y[:4],rcond=None)
 if s[-1]<1.e-10:return dict(rank=int((s>=1.e-10).sum()))
 err=y-M@x
 v=float(max(abs(err[4:])))
 return dict(rank=2,beta=x.tolist(),training=float(max(abs(err[:4]))),test=v,condition=float(s[0]/s[-1]))
def run():
 t=np.arange(4097)/128
 records={tag:channels(np.array([gaussian(tag,j,t) for j in range(3)])) for tag in tags}
 records['mimic']=channels(shells('01034',t)[0])
 out={}
 for stride in (16,8,4,1):
  for name,A,B in filters(t[::stride]):
   for label,gain in [('equal',[1,1]),('scaled',[.17,3.1]),('weak',[.001,1]),('missing',[0,1])]:
    rows={tag:check(z[:,::stride],A,B,gain) for tag,z in records.items()}
    missing=[k for k,v in rows.items() if v['rank']<2]
    if label=='missing':
     assert len(missing)==86
     continue
    candidates=[k for k in records if k not in missing and k!=ref]
    closest=min(candidates,key=lambda k:rows[k]['test'])
    fp=sum(r['classes'][k] for k in candidates if k!='mimic' and rows[k]['test']<=threshold)
    out[f'{stride}/{name}/{label}']=dict(closest=closest,fp=fp,missing=missing,rows=rows)
    if label=='equal':print(stride,name,'aff',rows[ref]['test'],rows[ref]['beta'],'nearest',closest,rows[closest]['test'],'mimic',rows['mimic']['test'],'fp',fp,'singular',missing,flush=True)
 Path('test.json').write_text(json.dumps(out))
if __name__=='__main__':run()
