import numpy as np,csv,json
from pathlib import Path
from itertools import combinations
def read(n,k):
 rows=csv.DictReader(open(Path(f'../../round{n}/compact/timing.csv')))
 return np.array([float(x['calibrated']) for x in rows if x['name' if n!=550 else 'label']==k and int(x['R'])==88])
z=read(540,'cut')
p=read(540,'mirror');n=read(544,'minus');u=read(550,'ii')
F=(p-n)/2;G=u-(p+n)/2;Q=(p+n)/2-z
X=np.column_stack((F,G))
ctr=lambda x:x-np.mean(x,axis=0)
rms=lambda y:np.sqrt(np.mean(abs(y)**2))
def solve(y,idx=np.arange(5)):
 H=ctr(X[idx]);b=ctr(y[idx]-z[idx])
 sv=np.linalg.svd(H,compute_uv=False)
 a=np.linalg.lstsq(H,b,rcond=None)[0]
 yh=z+X@a+Q*(a@a)
 err=rms(ctr(y[idx]-yh[idx]))
 return a,yh,err,sv
if __name__=='__main__':
 y=np.load('blind.npz')['y']
 out=[]
 for count in range(2,6):
    for sel in combinations(range(5),count):
        a,yh,err,sv=solve(y,np.array(sel))
        rank=1 if count==2 else 2
        radius=np.sqrt(count)*.005/sv[-1] if rank==2 else None
        out.append([' '.join(map(str,sel)),rank,*sv,*a,err,radius])
    if count>2:
        S=[r[-1] for r in out if len(r[0].split())==count]
        print('subset',count,'radii',min(S),max(S))
 with open('subsets.csv','x') as f:
    c=csv.writer(f);c.writerow('index rank smax smin re im rms bound'.split());c.writerows(out)
 a,yh,err,sv=solve(y)
 print('complete',a,sv,err,yh.mean())
 pred=dict(real=float(a[0]),imag=float(a[1]),mean=float(yh.mean()),nuisance=float((yh-z).mean()),rms=float(err))
 with open('forecast.json','x') as f:json.dump(pred,f,sort_keys=True)
