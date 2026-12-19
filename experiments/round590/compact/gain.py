"""After-unblinding gain sensitivity on four-anchor compact ranging."""
from fit import *
import json
obs=np.load('blind.npz')['raw']
truth=np.array([a['distance'] for a in json.load(open('sealed.json'))['cases']])
predict=interpolate([0,1,2,3])
def test(y,mode,relaxed):
 def obj(q):
    b,X=affine(predict(q))
    r=representation(y,mode).ravel()
    B=representation(b,mode).ravel();A=representation(X,mode).reshape(-1,8)
    if relaxed:
        A=np.column_stack([B,A])
    else:r=r-B
    coef=np.linalg.lstsq(A,r,rcond=None)[0]
    return np.linalg.norm(r-A@coef)/np.sqrt(len(r)),coef[0]
 g=minimize_scalar(lambda q:obj(q)[0],method='bounded',bounds=(250,305))
 return g.x,*obj(g.x)
for mode in ('direct','slope'):
 for scale,relax in [(1,False),(1.01,False),(.99,False),(1,True),(1.01,True)]:
    vals=np.array([test(y*scale,mode,relax) for y in obs.transpose(3,0,1,2)])
    print(mode,scale,relax,'D error',vals[:,0]-truth,'gains',vals[:,2] if relax else '-','residuals',vals[:,1])
cases=json.load(open('sealed.json'))['cases']
rows=[r for r in csv.DictReader(open('scores.csv')) if r['mode']=='primary']
for mode in ('direct','slope'):
 for scale in [1,.85,1.15]:
    diffs=[]
    for i,Y in enumerate(obs.transpose(3,0,1,2)):
        q,_,g=test(Y*scale,mode,True)
        L,R,b,y,*_=fit(Y*scale/g,*predict(q),.68,.92,slice(None),False)
        diffs.append([abs(q-truth[i]),abs(L-complex(*cases[i]['left'])),abs(R-complex(*cases[i]['right'])),abs(y-float(rows[i]['trueY'])),abs(b-float(rows[i]['trueBias']))])
    print(mode,'gain',scale,'max errors D,L,R,Y,bias',np.max(diffs,axis=0))
