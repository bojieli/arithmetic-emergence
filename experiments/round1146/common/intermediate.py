from verify import *
from alternative import extend
def factor(v,h,dt=.05):
 m2=(2-2*np.cos(4*np.pi/5))/8
 k=np.sqrt(m2)*v/np.sqrt(1-v*v)
 def omega(h):
  a=np.sin(k*h/2)**2
  return 2/dt*np.arcsin(dt*np.sqrt(m2+4*a*(1+a/3)/h**2)/2)-k*v
 return omega(1)/omega(h)
def evaluate(group,tags):
 paths={'middle':dict(rest='1148/space',axial='1148/space',wide='1148/space'),'half':dict(rest='1138/spatial',axial='1138/spatial',wide='1147/wide')}
 base=[raw(a) for a in cases['joint']]
 ref=PchipInterpolator(*base[0],extrapolate=False)
 def load(tag):
  root=Path('../../round'+paths[group][tag]+'/compact')
  f=np.load(root/(tag+'-modes.npz'))['nominal']
  p=phase(f[:,5]+1j*f[:,6])
  T,h,dt,v,b=np.load(root/(tag+'.npz'))['params']
  assert h==(2/3 if group=='middle' else .5) and dt==.05 and b==1
  return p,np.arange(len(p))*np.sqrt(1-v*v),v,h
 records=[]
 newref=load('rest')
 for tag in tags:
  p,t,v,h=load(tag)
  rawphase,fulltime=get(tag)
  for method,mult in [('raw',1.),('scaled',factor(v,h))]:
   x=p[2000:]*mult
   def score(key,y,mask,old):
    ix=np.flatnonzero(mask)
    w,i,j,val,n=table_score(y,t[2000:][mask])
    span=lambda a,b:1e6*((a[-1]-a[0])/(b[-1]-b[0])-1)
    whole=span(y,t[2000:][mask]);comp=span(old,fulltime[mask])
    records.append(dict(group=group,tag=tag,method=method,mult=mult,key=key,covered=len(ix),first=ix[0]+2000,last=ix[-1]+2000,n=n,worst=w,signed=val,i=ix[i]+2000,j=ix[j]+2000,whole=whole,base=comp,change=whole-comp))
    print(group,tag,method,key,len(ix),round(w,4),round(whole,4),round(whole-comp,4))
   for key in ['joint-f371','joint-s399','joint-f500','joint-s500']:
    d=np.load('tables/'+key+'.npz')
    fit=lambda z:np.interp(z,d['x'],d['y'])
    mask=(d['x'][0]<=x)&(x<=d['x'][-1])
    score(key,fit(x[mask]),mask,fit(rawphase[mask]))
   mask=(x>=0)&(x<=base[0][0][-1])
   for label,ids in [('rest',[0]),('slow',[0,1]),('fast',[0,2]),('all',[0,1,2])]:
    fit=lambda z:np.mean([extend(z,*base[k],ref) for k in ids],axis=0)
    score(label,fit(x[mask]),mask,fit(rawphase[mask]))
   if method=='raw':
    fun=PchipInterpolator(*newref[:2],extrapolate=False)
    mask=(x>=0)&(x<=newref[0][-1]);score('newref',fun(x[mask]),mask,ref(rawphase[mask]))
 with open(group+'-'+tags[-1]+'.csv','w') as g:
  w=csv.DictWriter(g,fieldnames=records[0]);w.writeheader();w.writerows(records)
if __name__=='__main__':
 if len(sys.argv)>1:evaluate(sys.argv[1],sys.argv[2:])
 else:
  for v in [0,.3,.5]:
   for h in [2/3,.5]:print(v,h,factor(v,h))
