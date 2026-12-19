import csv,numpy as np,hashlib
from pathlib import Path
from evaluate import t,d,r,w,field
sel=np.isin(r,[80,88,96])
ref=np.load('../../round547/compact/data/a_0_0_rest_2_0.05_1100.npz')
uni=np.load('../../round547/compact/data/b_260_0_flat_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def score(a,N=64,l=1):
 g=field(a,0,N,l)[:,sel];u=field(uni,0,N,l)[:,sel]
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-uni['phi'])/slope(ref['phi'])-w@(g-u)-kin)
rms=lambda x:np.sqrt(np.mean(abs(x)**2))
def vel(a,k):return np.array([q[k] for q in a])
def rowrms(x):return np.sqrt((abs(x)**2).mean(0))
for row in open('projection.sha256'):
 h,path=row.split()
 assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h
assert hashlib.sha256(Path('empirical.npz').read_bytes()).hexdigest() in Path('predictions.txt').read_text()
emp=np.load('empirical.npz')
f=open('timing.csv','w');c=csv.writer(f);c.writerow('label j R calibrated prediction empirical_centered xend vmax'.split())
J=[0,1,2,-2,-1]
out={};pred={}
read=lambda j,k:np.load(f'data/b_260_{j}_{k}_2_0.05_1100.npz')
for k,q in [('ii','common'),('i1','mixed')]:
 a=[read(j,k) for j in J];p=[np.load(f'../tide/{q}_{i}.npz') for i in range(5)]
 y=np.array([score(b) for b in a]);b=vel(p,'net');out[k]=y;pred[k]=b
 print(k,'means obs,proj, SD obs,proj, mean error, centered error, pass',y.mean(0),b.mean(0),y.std(0),b.std(0),(y-b).mean(0),(y-b).std(0),abs((y-b).mean(0)[1])<.25,(y-b).std(0)[1]<.025)
 print('empirical RMS',rowrms(y-y.mean(0)-emp[k]),'pass',rowrms(y-y.mean(0)-emp[k])[1]<.005)
 print('j88',y[:,1],b[:,1])
 print('numerics',max(np.max(abs(score(q,32)-score(q))) for q in a),max(np.max(abs(score(q,64,2)-score(q))) for q in a))
 for i,j in enumerate(J):
    for l,R in enumerate([80,88,96]):c.writerow([k,j,R,y[i,l],b[i,l],emp[k][i,l],a[i]['x'][-1],max(abs(a[i]['v']))])
 for tag in ('x','v'):
    Y=vel(a,tag);P=vel(p,tag)
    print(tag,'RMS, max, diff RMS, relative err',rms(Y),np.max(abs(Y)),rms(Y-P),rms(Y-P)/rms(Y))
 path=Path(f'data/w_b_260_0_{k}_2_0.05_1100.npz')
 if path.exists():
    z=np.load(path);s=p[0]['s'][z['t']]
    for l in [1,2]:
        x=z[f'fixed_64_{l}']/z['fixed_64_0'];yh=s[:,:,l]/s[:,:,0]
        for idx in [slice(2),2]:
            print('angle',l,idx,'RMS observed, predicted, relative',rms(x[:,idx]),rms(yh[:,idx]),rms((x-yh)[:,idx])/max(rms(yh[:,idx]),1e-30))
p=np.array([np.load(f'../../round540/tide/wide_140_{j}.npz')['net'] for j in range(5)])
c90=(out['ii']+emp['full'])/2-out['i1'];cproj=(pred['ii']+p)/2-pred['i1']
print('C90 j',c90[:,1],cproj[:,1])
print('C90 means and SD',c90.mean(0),c90.std(0),cproj.mean(0),cproj.std(0))
print('C90 cosine, additive, projection errors',rowrms(c90-emp['C']),rowrms(c90),rowrms(c90-cproj),'cos pass',rowrms(c90-emp['C'])[1]<.005)
a=read(0,'i1');b=read(0,'flip')
print('reflection x v rate',max(abs(a['x']+b['x'])),max(abs(a['v']+b['v'])),max(abs(score(a)-score(b))))
