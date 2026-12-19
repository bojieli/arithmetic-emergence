import numpy as np,csv
from pathlib import Path
def load(n,k):
 root=Path(f'../../round{n}/compact')
 q=np.load(root/'data'/f'w_b_260_0_{k}_2_0.05_1100.npz')
 mode='fixed' if 'fixed_64_0' in q else 'boost'
 def ratio(l):return q[f'{mode}_64_{l}'][:,:2]/q[f'{mode}_64_0'][:,:2]
 rows=csv.DictReader(open(root/'timing.csv'))
 rate=next(float(row['centered'] if n==547 else row['calibrated']) for row in rows if row['R']=='88' and row['j']=='0' and (n==547 or row['name' if n!=550 else 'label']==k))
 return np.array([ratio(2),ratio(1)]),rate
zs,z=load(540,'cut')
ps,p=load(540,'mirror')
ns,n=load(544,'minus')
os,o=load(547,'opp')
ix,i=load(550,'ii')
mx,m=load(550,'i1')
F=(p-n)/2;G=i-(p+n)/2;QS=(p+n)/2-z;QD=o-z
A=(ps[0]-ns[0])/2;B=ix[0]-(ps[0]+ns[0])/2
C=(ps[0]+ns[0])/2-zs[0];E=os[0]-zs[0]
U=os[1];V=U-2*mx[1] # D=(1−i)/2 in mixed
def predict(S,D):return z+F*S.real+G*S.imag+QS*abs(S)**2+QD*abs(D)**2
def fit(z,a,b,idx,order):
 def vals(x):
    v=np.diff(x[idx],n=order,axis=0).ravel()
    return np.r_[v.real,v.imag]
 y=vals(z);X=np.column_stack((vals(a),vals(b)))
 sv=np.linalg.svd(X,compute_uv=False)/np.sqrt(len(y)/2)
 x=np.linalg.lstsq(X,y,rcond=None)[0]
 return complex(*x),sv
def inverse(s,d,idx,order,steps):
 D,vs=fit(d,U,V,idx,order)
 S,us=fit(s-zs[0],A,B,idx,order)
 for _ in range(steps):
    S,_=fit(s-zs[0]-C*abs(S)**2-E*abs(D)**2,A,B,idx,order)
 return S,D,predict(S,D),*us,*vs
def modes():
 for mode,idx,order,steps in [('full',np.s_[:,:],0,4),('linear',np.s_[:,:],0,0),('diff',np.s_[:,:],1,4),('inner',np.s_[:,0],0,4),('outer',np.s_[:,1],0,4),('64',np.s_[:64,:],0,4),('16',np.s_[:16,:],0,4),('4',np.s_[:4,:],0,4),('1',np.s_[:1,:],0,4),('1inner',np.s_[:1,0],0,4),('1outer',np.s_[:1,1],0,4)]:
    yield mode,(idx,order,steps)
if __name__=='__main__':
 q=np.load('blind.npz')
 with open('forecast.csv','x') as f:
    c=csv.writer(f);c.writerow('test case L R rate smax smin dmax dmin'.split())
    for mode,args in modes():
        for k in range(5):
            S,D,y,*rest=inverse(q['s'][:,:,k],q['d'][:,:,k],*args)
            c.writerow([mode,k,S-D,S+D,y,*rest])
