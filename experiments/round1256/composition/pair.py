from run import *
from itertools import combinations
score_src=Path('../../round1254/echo/score.py').read_text()
exec(score_src[score_src.index('from scipy'):score_src.index('def analyze():')])
def local(k,h,lag,b,T):
 return np.load(Path(k if k!='11' else '../../round1255/nativeecho')/'data'/f'{h}_{lag}_{b}_{T}.npz')['q']
def compare(h,b,k):
 a=local(k,h,360,b,3072)
 r=local(k,h,0,0,3104)
 t=a['t'];T=t+b*delay(t,360)
 ages=[]
 for m in 'ab':
    e=PchipInterpolator(signal(r,m,'positive')[0],r['t'],extrapolate=False)(signal(a,m,'positive')[0])
    assert np.isfinite(e).all()
    ages.append(e-T)
 return t,T,np.array(ages)
if __name__=='__main__':
 rows=[]
 for h in (1,.5):
    for b in (1,-1):
        z={}
        for k in ('21','11','12'):
            t,T,Y=compare(h,b,k)
            for j,m in enumerate('ab'):z[k+m]=Y[j]
        for left,right in combinations(z,2):
            result=score(t,T,z[left]-z[right])
            rows.append(dict(h=h,b=b,left=left,right=right,**result))
        sub=rows[-15:]
        for k,l in combinations(['21','11','12'],2):
            data=[r for r in sub if r['left'][:2]==k and r['right'][:2]==l]
            print(h,b,k,l,'aa ab ba bb',*[round(abs(r['peak']),2) for r in data],'max age',round(max(abs(r['age']) for r in data),5))
 save('pairs',rows)
