from predict import *
from scipy.interpolate import CubicSpline
P={}
for row in csv.DictReader(open('predictions.csv')):
    P[row['h'],int(row['D']),row['kind'],row['k'],int(row['i']),int(row['j'])]=row
def score(h,D,k,r,s=0):
    pair={'M':'mw','W':'pair','P':'pw'}[k];iso={'M':'m','W':'iso','P':'p'}[k]
    if not (path(iso,D,h).exists() and path(pair,D,h).exists()):return
    a=track(pair,D,h,r,s)
    b=track(iso,D,h,r)
    assert np.min(np.diff(b[:,6]))>0
    age=CubicSpline(b[:,6],t,extrapolate=False)(a[:,6])
    for i,j in windows(D):
        sl=slice(i,j+1)
        assert np.isfinite(age[sl]).all()
        rate=lambda y:slope(y,i,j)
        def forecast(kind,component='total'):
            return float(P[h,D,kind,k,i,j][component])
        shift=1e6*rate(age-t)
        raw=1e6*(rate(a[:,6])/rate(b[:,6])-1)
        z=t[sl]-(i+j)/2
        A=np.stack([np.ones_like(z),z,*[f(2*p[sl,6])*z**m for p in [a,b] for m in range(3) for f in [np.cos,np.sin]]],axis=1)
        cleaned=1e6*np.linalg.lstsq(A,age[sl]-t[sl],rcond=None)[0][1]
        pred=forecast('point')
        yield dict(h=h,D=D,k=k+('R' if s else ''),r=r,i=i,j=j,raw=raw,age=shift,clean=cleaned,
                probe=forecast('point','probe'),stationary=pred-forecast('point','source'),point=pred,
                body=forecast('body'),sphere=forecast('sphere'),small=forecast('small'),large=forecast('large'),
                err=shift-pred,delay=age[j]-j,amp=np.min(a[sl,5]/b[sl,5]),width=np.max(a[sl,4]/b[sl,4]))
def display(rows,columns):
    print('h D k r i j',*columns)
    for row in rows:
        print(*list(row.values())[:6],*(f'{row[u]:.5f}' for u in columns))
if __name__=='__main__':
    data=[];diff=[]
    for h in ['.04','.08']:
        for D in [200,240]:
            print(h,D,'iso W max phase difference',np.max(abs(track('iso',D,h)[:,6]-track('w',D,h,s=1)[:,6])))
            for r in (36,28,42):
                buf={k:list(score(h,D,k[0],r,int(len(k)>1))) for k in ['W','M','P','WR']}
                for batch in buf.values():data.extend(batch)
                for a,b in [('M','W'),('P','W'),('P','M'),('WR','W')]:
                    for x,y in zip(buf[a],buf[b]):
                        q=x.copy()
                        q['k']=a+'-'+b
                        for u in list(q)[6:]:q[u]-=y[u]
                        diff.append(q)
    write(data,'scores.csv');write(diff,'differences.csv')
    display((x for x in data if x['i']==480 and x['j']==720 and x['r']==36),'raw age clean probe stationary point body err delay amp width'.split())
    display((x for x in diff if x['i']==480 and x['j']==720),'raw age clean point err'.split())
    display((x for x in diff if x['r']==36 and x['h']=='.04' and x['k']!='WR-W'),'raw age clean point body sphere small large err'.split())
