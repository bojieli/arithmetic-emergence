from early import Z,estimate
from radial import *
import csv,sys
def grab(K,code):
 if code.startswith('low'):w,f=shapes['phase'+code[3:]][0],1/np.sqrt(g)
 else:w,f=shapes[code]
 a=subprocess.check_output(['./slices',str(K),str(w),str(f)])
 y=np.frombuffer(a,dtype=float).reshape(3,5,210)
 x=np.sqrt(100+Z**2)*1.5
 i=np.floor(x).astype(int);u=x-i
 z=sum(y[:,:,i+h]*np.prod([(u-j)/(h-j) for j in range(-3,5) if h!=j],axis=0) for h in range(-3,5))
 return (z*np.exp(-2j*K*np.pi*np.arange(5)/5)[None,:,None]).mean(1)/np.sqrt(100+Z**2)
def run(r,K):
 d=np.load(f'{r}-{K}.npz')['q4'];rows=[]
 code={1174:'phase',1182:'rate',1185:'',1187:'low'}[r]
 for name in ['rest']+([code+'vol',code+'curv'] if code else []):
  a=grab(K,name)
  for i,age in enumerate((200,320,480)):
   z=d[i];b=a[i]
   row=dict(run=r,K=K,age=age,name=name,amp_rel=np.linalg.norm(abs(z)-abs(b))/np.linalg.norm(abs(z)),width=estimate(b)['width'],axis=estimate(b)['axis'],actual_width=estimate(z)['width'],actual_axis=estimate(z)['axis'])
   rows.append(row)
   print(r,K,name,age,*[round(float(v),5) for v in list(row.values())[4:]])
 with open(f'slice-{r}-{K}.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
