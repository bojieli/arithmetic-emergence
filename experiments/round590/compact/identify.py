from spectral import *
import itertools
paths={260:Path('../../round572/dev'),280:Path('../../round579/distance'),290:Path('../../round572/projection')}
def representation(x,mode):
 if mode=='direct':return x
 if mode=='slope':return np.diff(x,axis=0)
 if mode=='curvature':return np.diff(x,n=2,axis=0)
 if mode=='dipole':return x[:,:,0]
 if mode=='even':return x[:,:,1]
 if mode=='inner':return x[:,0]
 if mode=='outer':return x[:,1]
 if mode=='short':return x[:16]
 if mode=='snapshot':return x[0]
 if mode=='average':return x.mean(0)
 raise KeyError(mode)
def affine(M):
 e,o,_=M
 b=np.stack([np.zeros_like(e[:,:,0]),e[:,:,0]],axis=2)
 x=np.zeros((*b.shape,8))
 x[:,:,1,:4]=e[:,:,1:];x[:,:,0,4:]=o
 return b,x
def discrepancy(M,y,mode):
 b,x=affine(M)
 r=representation(y-b,mode).ravel();X=representation(x,mode).reshape(-1,8)
 w=np.linalg.lstsq(X,r,rcond=None)[0]
 return np.linalg.norm(r-X@w)/np.sqrt(len(r)),np.linalg.norm(r)/np.sqrt(len(r)),np.linalg.matrix_rank(X)
def linearmix(M,N,alpha):
 return tuple((1-alpha)*a+alpha*b for a,b in zip(M,N))
def modes():
 return ['direct','slope','curvature','dipole','even','inner','outer','short','snapshot','average']
def run():
 data=np.load('blind.npz')['raw']
 models={D:model(p) for D,p in paths.items()}
 with open('candidates.csv','x') as q,open('distance.csv','x') as out:
    c=csv.writer(q);c.writerow('case D L R bias y norm smin'.split())
    r=csv.writer(out);r.writerow('case mode chosen runnerup last best second third gap ratio'.split())
    for j in range(5):
        y=data[...,j]
        for D,M in models.items():
            c.writerow([j,D,*fit(y,*M,.68,.92,slice(None),False)])
        for mode in modes():
            for k,prefix in [(0,'affine'),(1,'zero')]:
                err={D:discrepancy(M,y,mode)[k] for D,M in models.items()}
                ordered=sorted(err,key=err.get)
                a,b,d=(err[D] for D in ordered)
                r.writerow([j,prefix+'_'+mode,*ordered,a,b,d,b-a,b/max(a,1e-18)])
    with open('interpolate.csv','x') as o:
        w=csv.writer(o);w.writerow(['case','mode','distance','error'])
        for i,j in itertools.product(range(5),['direct','slope']):
            vals=[]
            for D in range(260,291):
                M=linearmix(models[260],models[290],(D-260)/30)
                vals.append((discrepancy(M,data[...,i],j)[0],D))
            err,D=min(vals);w.writerow([i,j,D,err])
if __name__=='__main__':run()
