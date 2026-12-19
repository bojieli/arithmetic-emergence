import numpy as np
from pathlib import Path
import csv
from collections import defaultdict
raw={}
for num in (496,502,504,509):
    with next(Path('../..').glob(f'round{num}/*/retarded.csv')).open() as f:
        for r in csv.DictReader(f):
            p=r['p']
            side=int(r['side'])
            if side and p[0]==p[1]:continue
            if side:p=p[::-1]
            if r['kind'] not in ['pair','reverse'] or r['T']!='1100' or (r['start'],r['end'])==('700','1100'):continue
            idx=(num,p,int(r['D']),r['kind'],int(r['j']),int(r['start']),float(r['h']),float(r['dt']),int(r['width']))
            assert idx not in raw
            raw[idx]=np.array([float(r[k])*1e6 for k in ('retarded','kinetic','measured')])
def get(nums,D,dt=.1,h=2,w=40,kind='pair',phase='zero',late=False,pairs=None):
    out={}
    for (n,p,d,k,j,t,dx,s,a),v in raw.items():
        if n not in nums or d!=D or kind!=k or dx!=h or a!=w or (late and t!=900) or (pairs and p not in pairs):continue
        if phase=='zero' and j or phase=='other' and not j:continue
        if dt=='rich':
            if s!=.05:continue
            v=(4*v-raw[n,p,d,k,j,t,dx,.1,a])/3
        elif s!=dt:continue
        assert (p,j,t) not in out
        out[p,j,t]=v
    return out
def averaged(data):
    rows=defaultdict(list)
    for (p,j,t),v in data.items():rows[p,0,t].append(v)
    return {key:np.mean(v,axis=0) for key,v in rows.items()}
def arrays(d):
    names=sorted(d)
    i=np.array([ord(k[0][0])-97 for k in names])
    return i,np.array([d[k] for k in names]).T
def design(data,model):
    i,(G,K,y)=arrays(data)
    m=np.eye(4)[i]
    Z=np.zeros_like(y)
    return {'fixed':(Z[:,None],y-G-K),'scalar':(G[:,None],y),'scalar_r':(m*G[:,None],y),'common':(np.stack([G,K],1),y),'g_r':(m*G[:,None],y-K),'b_r':(m*K[:,None],y-G),'both_r':(np.concatenate([m*G[:,None],m*K[:,None]],1),y)}[model]
def rms(v):return np.mean(v*v)**.5
models=['fixed','scalar','scalar_r','common','g_r','b_r','both_r']
def check(dt,late=False,ab=False):
    train=get([496,502],220,dt,late=late)
    tests={'train':train,'phase':get([504],220,dt,phase='other',late=late),'reverse':get([504],220,dt,kind='reverse',phase='all',late=late),'aligned260':get([496,502],260,dt,late=late)}
    for D in (260,300):
        data=get([509],D,dt,phase='all',late=late)
        tests['all'+str(D)]=data
        tests['avg'+str(D)]=averaged(data)
        tests['rev'+str(D)]=get([509],D,dt,phase='all',late=late,kind='reverse')
    if ab:
        train=averaged(get([504],220,dt,phase='all',pairs=['ab','ba']))
        tests={'train':train,**{k:{a:b for a,b in v.items() if a[0] in ['ab','ba']} for k,v in tests.items() if k not in ['train','phase','aligned260']}}
    print('dt',dt,'late',late,'ABmean',ab)
    print('groups',list(tests.keys()),'counts',list(map(len,tests.values())))
    i,(G,K,y)=arrays(train)
    for j in [-1,*np.unique(i)]:
        keep=i==j if j>=0 else i>=0
        q=np.stack((G[keep],K[keep]),axis=1)
        corr=q[:,0]@q[:,1]/np.linalg.norm(q[:,0])/np.linalg.norm(q[:,1])
        print('group',j,'cosine',round(corr,6),'cond',round(np.linalg.cond(q),1),'db/dg',round(-(q[:,0]@q[:,1])/(q[:,1]@q[:,1]),2))
    for model in models:
        A,b=design(train,model)
        c=np.linalg.lstsq(A,b,rcond=None)[0]
        residuals=[]
        for name,d in tests.items():
            X,z=design(d,model)
            residuals.append(rms(z-X@c))
        print(model,' '.join('%.3f'%v for v in residuals),'coeff',' '.join('%.6f'%v for v in c))
        yield [dt,late,ab,model,*residuals,*c]
if __name__=='__main__':
    for dt in [.1,.05,'rich']:
        for late,ab in [(False,False),(True,False),(False,True)]:
            list(check(dt,late,ab))
