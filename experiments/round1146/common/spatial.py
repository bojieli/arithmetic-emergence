from verify import *
from alternative import extend
paths={'space':dict(rest='1138/spatial',axial='1138/spatial'),'long':dict(rest='1147/wide',wide='1147/wide'),'joint':dict(rest='1150/wide',wide='1150/wide',axial='1152/axial')}
def read(group,tag):
 root=Path('../../round'+paths[group][tag]+'/compact')
 a=np.load(root/(tag+'-modes.npz'))['nominal']
 x=phase(a[:,5]+1j*a[:,6])
 par=np.load(root/(tag+'.npz'))['params'];v=par[3]
 assert par[1]==.5 and par[2]==(.025 if group=='joint' else .05)
 return x,np.sqrt(1-v*v)*np.arange(len(x))
def transfer(group):
 data=[raw(k) for k in cases['joint']]
 F=PchipInterpolator(*data[0],extrapolate=False)
 records=[]
 for tag in paths[group]:
  p,t=(u[2000:] for u in read(group,tag))
  def score(code,x,y):
   ix=np.flatnonzero((p>=x[0])&(p<=x[-1]))
   assert len(ix)==len(y) and np.isfinite(y).all()
   w,i,j,v,n=table_score(y,t[ix])
   records.append(dict(group=group,record=tag,code=code,covered=len(ix),first=ix[0]+2000,last=ix[-1]+2000,worst=w,signed=v,i=ix[i]+2000,j=ix[j]+2000,count=n))
   print(group,tag,code,len(ix),round(w,5),ix[i]+2000,ix[j]+2000)
  for code in ('joint-f371','joint-s399','joint-f500','joint-s500'):
   a=np.load('tables/'+code+'.npz')
   x=a['x'];u=p[(p>=x[0])&(p<=x[-1])]
   score(code,x,np.interp(u,x,a['y']))
  x=data[0][0];u=p[p<=x[-1]]
  for name,ix in [('rest',[0]),('slow',[0,1]),('fast',[0,2]),('all',[0,1,2])]:
   score(name,x,np.mean([extend(u,*data[k],F) for k in ix],axis=0))
  for ref in ([group,'space'] if group=='long' else [group]):
   x,y=read(ref,'rest');u=p[p<=x[-1]]
   score('new'+ref,x,PchipInterpolator(x,y,extrapolate=False)(u))
 with open(group+'.csv','w') as g:
  x=csv.DictWriter(g,fieldnames=records[0]);x.writeheader();x.writerows(records)
if __name__=='__main__':
 for case in sys.argv[1:]:transfer(case)
