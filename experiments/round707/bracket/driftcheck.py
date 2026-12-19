from step import *
rows=values();out={}
for dt in [.025,.05]:
 w=[];rs=[]
 for key in 'abcd':
  path=Path(f'drift_{key}_{str(dt)[1:]}.npz')
  if not path.exists():continue
  d=np.load(path)
  rates=np.array([rows[key,dt][j][2] for j in [1,2]])*1e12
  print(dt,key,'expected e-12',rates)
  for name,y in d.items():
   if name=="f":continue
   t=np.arange(len(y))*1e4;t-=t.mean()
   x=np.log(y/y[0]);g=(x[-1]-x[0])*1e12/np.ptp(t)
   fit=(t/(t@t)*1e12)@x[:,:,0]
   print(name,'radial',g[:,0].round(3),'central',g[:,1].round(3),'carrier',round(g[0,2],3),'all',fit.round(3),'err %',((g[:,0]/rates-1)*100).round(3))
   out[dt,key,name]=g[:,0]
   if name=='w200000':
    w.append(targets[key][0]);rs.append(g[1,0]/g[0,0])
 if len(w)==4 and np.all(np.diff(rs)>0) and rs[0]<1<rs[-1]:print('cross',np.interp(0,np.log(rs),w))

for name in ['x'+str(t) for t in range(120000,320001,40000)]:
 w=[];qs=[]
 for key in 'abcd':
  if (.05,key,name) not in out:continue
  r=(4*out[.025,key,name]-out[.05,key,name])/3
  t=targets[key][[5,8]]*1e12
  w.append(targets[key][0]);qs.append(r[1]/r[0])
  print('dt0',name,key,'measured e-12',r.round(3),'predicted e-12',t.round(3),'err %',((r/t-1)*100).round(3),'ratio',round(qs[-1],4))
 if len(w)==4 and np.all(np.diff(qs)>0) and qs[0]<1<qs[-1]:print(name,'cross',np.interp(0,np.log(qs),w))
