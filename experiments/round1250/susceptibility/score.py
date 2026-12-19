from run import *
import csv
def save(name,rows):
 with open(name+'.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
def score(name):
 scores=[]
 for path in sorted(Path('.').glob(f'{name}_*_768.npz')):
  _,h,d,T=path.stem.split('_')
  q=np.load(path)['y']
  t=q[:,0]
  for b in [.02,-.02]:
   T=t+b*shift(t)
   for o,method in [(3,'positive'),(2,'raw')]:
    err=b*(q[:,[o,o+4]]-shift(t)[:,None])
    ages=np.c_[err,err[:,1]-err[:,0]]
    for l,r in [(0,768),(112,208),(224,352),(368,464),(480,768)]:
     ids=np.where((t>=l)&(t<=r))[0]
     i,j=np.where(T[ids][None,:]-T[ids][:,None]>=32-1e-10)
     i,j=ids[i],ids[j]
     rates=(ages[j]-ages[i])*1e6/(T[j]-T[i])[:,None]
     pk=np.max(abs(rates),axis=0)
     scores.append(dict(h=h,div=d,b=b,method=method,start=l,end=r,first=pk[0],second=pk[1],pair=pk[2],age1=ages[ids[-1],0],age2=ages[ids[-1],1],avg1=(ages[ids[-1],0]-ages[ids[0],0])*1e6/(T[ids[-1]]-T[ids[0]]),avg2=(ages[ids[-1],1]-ages[ids[0],1])*1e6/(T[ids[-1]]-T[ids[0]]),charge=.02*np.max(abs(q[:,[5,9]]))))
 save(name+'_forecast',scores)
if __name__=='__main__':score('t')
