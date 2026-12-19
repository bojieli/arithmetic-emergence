import numpy as np,csv
from pathlib import Path
def rate(n,k):
 rows=csv.DictReader(open(Path(f'../../round{n}/compact/timing.csv')))
 return next(float(row['centered'] if n==547 else row['calibrated']) for row in rows if row['R']=='88' and row['j']=='0' and (n==547 or row['name' if n!=550 else 'label']==k))
z=rate(540,'cut');p=rate(540,'mirror');n=rate(544,'minus');o=rate(547,'opp');i=rate(550,'ii')
F=(p-n)/2;G=i-(p+n)/2;QS=(p+n)/2-z;QD=o-z
def predict(S,D):return z+F*S.real+G*S.imag+QS*abs(S)**2+QD*abs(D)**2
def modes():
 for n in [2,3,4,8,16,32,64,681]:
    yield f'diff{n}',slice(n),slice(None),1
    if n>=3:yield f'detrend{n}',slice(n),slice(None),2
 for n in [3,4,16]:
    yield f'inner{n}',slice(n),0,1
    yield f'outer{n}',slice(n),1,1
 for start in [100,200,300,400,500,600]:yield f'pair{start+400}',slice(start,start+2),slice(None),1
def inv(cal,b,sl,r,l):
 # time differencing; quadratic correction for the even terms
 Z,P,N,O,I,M=np.moveaxis(np.diff(cal[sl,r],n=l,axis=0),-1,0)
 Y=np.diff(b[sl,r],n=l,axis=0)
 A=(P-N)/2;B=I-(P+N)/2
 C=(P+N)/2-Z;E=O-Z
 U=O;V=O-2*M
 def mat(A,B,l):
    return np.stack([A[...,l].ravel(),B[...,l].ravel()],axis=1)
 av=mat(U,V,0);au=mat(A,B,1)
 sv=lambda m:np.linalg.svd(m,compute_uv=False)/np.sqrt(len(m))
 D=complex(*np.linalg.lstsq(av,Y[...,0].ravel(),rcond=None)[0])
 solve=lambda x:complex(*np.linalg.lstsq(au,x[...,1].ravel(),rcond=None)[0])
 S=solve(Y-Z)
 for _ in range(4):
    S=solve(Y-Z-C*abs(S)**2-E*abs(D)**2)
 return S,D,predict(S,D),*sv(au),*sv(av)
if __name__=='__main__':
 q=np.load('blind.npz');cal=np.load('cal.npz')
 with open('forecast.csv','x') as f:
    c=csv.writer(f);c.writerow('kind mode case L R rate smax smin dmax dmin'.split())
    for kind in cal.files:
        for mode,*args in modes():
            for j in range(5):
                S,D,v,*rest=inv(cal[kind],q[kind][...,j],*args)
                c.writerow([kind,mode,j,S-D,S+D,v,*rest])
