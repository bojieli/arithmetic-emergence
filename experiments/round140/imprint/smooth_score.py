import math,json,collections
def every(v):return v[0] if len(set(v))==1 else 5
def extract(x,threshold):
 n=[];z=[]
 for i in range(10,25,5):
  c,p,m,g,h=x[i:i+5]
  z.append(int(h))
  n.append((3*round(5*p/math.tau))%5 if m>=1e-6 and g>1e-6 and c>threshold else 5)
 return every(z),every(n)
def first(v):
 return next(((i,x)for i,x in enumerate(v)if i>=2 and x!=5 and x==v[i-1]==v[i-2]),(-1,5))
for threshold in [1e-12,1e-10]:
 print('Threshold',threshold)
 for j,r in json.load(open('smooth.json')):
  _,q,a,b,_,_,g,*_=j
  want=q*a*b%5 if min(a,b)>=0 and g else 5
  z,c=zip(*(extract(x,threshold)for x in r))
  t,z0=first(z);u,c0=first(c)
  print(g,a,b,'expected',want,'neutral',t,z0,'clock',u,c0,'at trigger',c[t]if t>=0 else None,'max simultaneous contrast %.3g'%max(min(x[10::5])for x in r if 26<=x[0]<=30),'any wrong',sum(k!=5 and k!=want for k in c))
