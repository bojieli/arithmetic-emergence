import numpy as np,glob
from pathlib import Path
def trace(path,t,j):
 a=np.loadtxt(path)
 v=np.polyfit(t,a[t,j],1)[0]
 u=a[:,j+1]+1j*a[:,j+2]
 w=-np.polyfit(t,np.unwrap(np.angle(u))[t],1)[0]
 return v,w,np.min(abs(u))/abs(u[0])
def panel(h,dt,T,R,w,v0,e0,start,track):
 t=np.arange(start,T-49)
 alpha=.06339981042209536 if w<.4 else .02698566803494
 j=0 if track=='peak' else 3
 print('panel',h,dt,T,R,w,v0,e0,start,track)
 bias={}
 for kind in ('neutral','charged','common','width','Y','gradient','mesh'):
  arr=[]
  for e in (-e0,e0):
   file=lambda v:Path('data/'+'_'.join(map(str,(h,dt,v,e,kind,T,R,w)))+'.txt')
   if not file(v0).exists():break
   v,om,n=trace(file(v0),t,j)
   if file(0.).exists():_,wr,nr=trace(file(0.),t,j)
   elif kind=='gradient':wr,nr=w,1
   else:break
   c=1+e if kind in ('charged','common') else 1
   y=np.log(om/wr/np.sqrt(1-(v/c)**2))
   k=(1+e if kind in ('neutral','common') else 1)/c-1
   pred=np.log1p(alpha*k*v*v/(c*c-v*v))
   arr.append((v,y,pred,min(n,nr)))
  if len(arr)!=2:continue
  a,b=np.array(arr)
  obs,model=(b[1:3]-a[1:3])*5e5
  bias[kind]=obs-model
  print(kind,'v %.6g %.6g minNorm %.4g obs %.5f static %.5f extra %.5f'%(a[0],b[0],min(a[-1],b[-1]),obs,model,bias[kind]))
 if len(bias)==7:
  print('sums neutral+charged %.5f common %.5f pieces %.5f asym %.5f'%(bias['neutral']+bias['charged'],bias['common'],sum(bias[k] for k in ('width','Y','gradient','mesh')),bias['neutral']-bias['charged']))
if __name__=='__main__':
 configs=set()
 for p in glob.glob('data/*neutral*.txt'):
  h,dt,v,e,_,T,R,w=Path(p).stem.split('_')
  if float(v)==0 or float(e)<0 or int(T)<1000:continue
  configs.add((float(h),float(dt),int(T),int(R),float(w),float(v),float(e)))
 for config in sorted(configs):
  for t in [200,400]:
   for x in ['peak','centroid']:panel(*config,t,x)
