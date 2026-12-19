from simulate import *
from scipy.interpolate import PchipInterpolator
import csv
def signal(a,mode,method):
 def val(prefix):return a[prefix+mode+'r']-1j*a[prefix+mode+'i']
 q=val('')
 m=.4156269377774534 if mode=='a' else .3594356706798569
 if method=='positive':q=(q+1j*val('d')/m)/2
 ang=-np.unwrap(np.angle(q/q[0]))
 assert np.diff(ang).min()>0 and np.diff(ang).max()<np.pi and abs(q/q[0]).min()>.05
 return ang
rows=[]
for p in sorted(Path('data').glob('*.csv')):
 h,d,k,b=p.stem.split('_')
 if float(b)==0:continue
 ref=np.genfromtxt(p.with_name('_'.join([h,d,k,'0.csv'])),delimiter=',',names=True)
 a=np.genfromtxt(p,delimiter=',',names=True)
 t=a['t'];T=t+float(b)*delta(t)
 assert t[-1]==768 and len(t)==1537
 for method in ['positive','raw']:
  errors=[]
  for m in 'ab':
   age=PchipInterpolator(signal(ref,m,method),ref['t'],extrapolate=False)(signal(a,m,method))
   assert np.isfinite(age).all()
   errors.append(age-T)
  errors.append(errors[1]-errors[0])
  for l,r in [(0,768),(112,208),(224,352),(368,464),(480,768)]:
   u=np.where((t>=l)&(t<=r))[0]
   i,j=np.where(T[u][None,:]-T[u][:,None]>=32-1e-10)
   i=u[i];j=u[j]
   pk=[np.max(abs((e[j]-e[i])*1e6/(T[j]-T[i]))) for e in errors]
   rows.append(dict(h=h,div=d,kind=k,b=b,method=method,start=l,end=r,peak=max(pk),first=pk[0],second=pk[1],pair=pk[2],age1=errors[0][u[-1]],age2=errors[1][u[-1]],launch=min(a['inner'][u]/a['non'][0]),current=min(a['inner'][u]/a['non'][u]),n=len(i)))
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for k in ['reduced','native']:
 for method in ['positive','raw']:
  for l in [0,112,224,368,480]:
   z=[r for r in rows if r['kind']==k and r['method']==method and r['start']==l]
   print(k,method,l,*(round(max(x[col] for x in z),2) for col in ['first','second','pair']),round(max(max(abs(x['age1']),abs(x['age2'])) for x in z),5),round(min(min(x['launch'],x['current']) for x in z),5))
