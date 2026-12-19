from run import *
import csv
from scipy.interpolate import PchipInterpolator
s=Path('../../round1254/echo/score.py').read_text()
exec(s[s.index('def signal('):s.index('def residual(')]+s[s.index('def score('):s.index('def analyze(')])
def write(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
def rms(a):return np.sqrt(np.mean(a*a))
results=[];tests=[];save={}
for k in cases:
 pred=np.load('../tangent/'+k+'.npz')
 for h in [.5,1]:
  estimates={'linear':pred['e']}
  for m in ['five','full']:
   ref=np.load(path((1,m,h,0,0)))['q']
   errors=[]
   for b in [1,-1]:
    r=np.load(path((1,m,h,k,b)))['q']
    t=r['t'];T=t+b*delay(t,k)
    assert np.array_equal(t,pred['t'])
    y=[];amp=1
    for j in 'ab':
     p,x,*_=signal(r,j,'positive');q,z,*_=signal(ref,j,'positive')
     amp=min(amp,x,z)
     y.append(PchipInterpolator(q,ref['t'],extrapolate=False)(p)-T)
    assert np.isfinite(y).all()
    errors.append(np.stack(y,1))
    ret=min(np.min(a['inner']/np.maximum(a['non'],a['non'][0])) for a in [ref,r])
    for label,e in zip(['a','b','pair'],y+[y[1]-y[0]]):
     tests.append(dict(k=k,h=h,m=m,b=b,label=label,ret=ret,amp=amp,**score(t,T,e)))
   odd=(errors[0]-errors[1])/2
   even=(errors[0]+errors[1])/2
   save[f'{k}_{h}_{m}']=odd
   late=t>=1200
   for model,prediction in estimates.items():
    a=odd[late];d=a-prediction[late]
    results.append(dict(k=k,h=h,m=m,model=model,zero=rms(a),error=rms(d),relative=rms(d)/rms(a),ordinary=rms(d[:,0])/rms(a[:,0]),central=rms(d[:,1])/rms(a[:,1]),even=rms(even[late])))
    print(k,h,m,model,*[round(v,6) for v in list(results[-1].values())[4:]])
   estimates[m]=odd
   g=tests[-6:]
   print('timing',round(max(abs(i['peak']) for i in g),2),round(max(i['age'] for i in g),6),round(min(i['ret'] for i in g),5))
write('tests',tests);write('results',results)
np.savez_compressed('odd.npz',**save)
