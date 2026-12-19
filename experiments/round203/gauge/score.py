import itertools,json,gzip,math
from pathlib import Path
def move(t,q,i,n=1):
 x,y,w,z=t
 return ((x+n*(i==0))%5,(y+n*(i==1))%5,(w+n*(i==2))%5,(z+q*x*n*(i==1))%5)
def gauge(t,s):return (*t[:3],t[3]*s%5)
count=0
for q,s in itertools.product(range(5),range(1,5)):
 for t in itertools.product(range(5),repeat=4):
  for i in range(3):
   for n in (-5,-4,-1,1,4,5):
    assert gauge(move(t,q,i,n),s)==move(gauge(t,s),s*q,i,n)
  for a,b in itertools.product(range(5),repeat=2):
   v=t
   for i,k in [(0,a),(1,b),(0,-a),(1,-b)]:v=move(v,q,i,k)
   assert v[:3]==t[:3]and(v[3]-t[3]-q*a*b)%5==0
   count+=1
print('loop checks',count)
def load(name):return list(map(json.loads,gzip.open(name+'.gz')))
base='../../round202/orientation/'
old=[(r,k)for r,k in zip(load(base+'inputs'),load(base+'key'),strict=True)if k[1][1]==1 and k[1][6]==15 and k[1][9]]
data=[]
for (r,(delay,j,peak)),v,p in zip(old,load('inputs'),json.loads(Path('predictions.json').read_text()),strict=True):
 q,start,s,lab,rss,forecast=p;a,b,c,d=j[2:6]
 data.append([max(abs(x-y)for x,y in zip(r,v,strict=True)),q==1,start==delay,abs(s-j[15])<.005,lab==(a*b-c*d)%5,math.dist(v[265:],forecast)/math.hypot(*v[265:])<.01])
print('paired maximum discrepancy',max(x[0]for x in data),'effective twist,time,shift,label,forecast',*[sum(x[i]for x in data)for i in range(1,6)])
assert len(data)==625
Path('results.json').write_text(json.dumps(data))
