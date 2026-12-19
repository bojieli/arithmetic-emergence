from freeze import *
from pathlib import Path
import csv
def load(folder,e=0.):
 p=Path(folder)
 paths=[p/f'mixed_{mode}_{e}_2100_1.5_0.05_70.npz' for mode in ('rest','kick')]
 if not all(x.exists() for x in paths):return
 return tuple(dict(np.load(x)) for x in paths)
def read(d,t0,track):
 i=np.arange(t0,2051)
 key='phase' if track=='peak' else 'pc'
 slope=lambda x,k:np.polyfit(i,x[k][i],1)[0]
 v=slope(d[1],track);r=slope(d[1],key)/slope(d[0],key)
 return v,np.log(r/np.sqrt(1-v**2))
def score(label,folder,start,track,eps,x,y,mode='kick',e=0.):
 ref=load('../../round557/local/1.00') if not e else load('../../round536/size',e)
 base=read(ref,start,track)[1]
 values=[]
 for ds in (-eps,eps):
  d=load(f'{folder}/{1+ds:.2f}',e)
  if d is None:return
  v,r=read(d,start,track)
  a,b=1+x*ds,1+y*ds
  k=(a/b-1)*v*v/(b*b-v*v)
  boost=.5*np.log((1-(v/b)**2)/(1-v*v))
  pred=change(a,b,v,start,track)
  static=boost+np.log1p(alpha*k)
  values.append([v,k,r-base,pred,static,r-base-boost])
 lo,hi=np.asarray(values); _,k,obs,pred,static,z=(hi-lo)/2
 return dict(label=label,e=e,start=start,track=track,vminus=lo[0],vplus=hi[0],minusPPM=1e6*lo[2],plusPPM=1e6*hi[2],errminusPPM=1e6*(lo[2]-lo[3]),errplusPPM=1e6*(hi[2]-hi[3]),halfPPM=obs*1e6,staticPPM=static*1e6,predPPM=pred*1e6,staticErrPPM=(obs-static)*1e6,corrErrPPM=(obs-pred)*1e6,z=z,k=k)
def test(e=0.,baseline=False):
 N='R565' if e else 'R557' if baseline else 'R578'
 C='R569' if e else 'R567' if baseline else 'R581'
 size=.02 if e or baseline else .01
 folders={N:'565/width' if e else '557/local' if baseline else '578/boost',C:'569/charged' if e else '567/neutral' if baseline else '581/charged'}
 cases=[(N,1,0,size),(C,0,1,size)]
 if not baseline and not e:
  cases+=[('R580',1,1,.02)]
  folders['R580']='580/common'
 rows=[]
 for start in [200,400]:
  for track in ['peak','centroid']:
   pts=[]
   for label,x,y,h in cases:
    d=score(label,'../../round'+folders[label],start,track,h,x,y,e=e)
    if d is None:continue
    rows.append(d);pts.append(d)
    print(label,e,start,track,'obs %.4f static %.4f pred %.4f error %.4f common %.4f'%(d['halfPPM'],d['staticPPM'],d['predPPM'],d['corrErrPPM'],d['staticErrPPM']))
   if len(pts)>=2 and pts[0]['label']==N and pts[1]['label']==C:
    p,q=pts[:2]
    fit=(p['z']-q['z'])/(p['k']-q['k'])
    print(N,C,e,start,track,'combined %.7f err%% %.4f common %.4f'%(fit,100*(fit/alpha-1),1e6*(p['z']-p['k']*fit)))
 return rows
rows=[]
for e,base in [(0.,True),(-.005,False),(.005,False),(0.,False)]:rows+=test(e,base)
with open('scores.csv','w') as f:
 writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
