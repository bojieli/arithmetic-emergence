from stretch984 import *
import stretch984 as mod
def lookup(q,m):
 s,h,dt,n=m
 if n==4 or s==1:return state(q,m)
 return np.load(f'../../round982/stretch/s{s}_fields_{model.tag[q]}_{h}_{dt}_{n}.npz')
model.state=lookup
for k in sys.argv[1:]:
 s=int(k)
 model.T=np.arange(529+552*s)
 for q in 'lmp':
  data=[]
  for n in [1,4]:
   o,e,*_=forecast(q,(s,1.,.0625,n))
   data.append([x[-89:-8].mean(0) for x in (o,e)])
  b,a=np.array(data)
  print(s,q,'monopole',b[1].round(3),'plane',a[1].round(3),'angular',(a[1]-b[1]).round(3),'odd mismatch',abs(a[0]-b[0]).max())
