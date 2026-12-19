import json,gzip,math
A=[r for _,r in map(json.loads,gzip.open("data.jsonl.gz","rt"))][:4]
ref={tuple(k):r for k,r in json.load(open("../../round139/transport/focus.json"))}
B=[ref[8,1,a,b,1,1,.001,120,.15,1]for a,b in [(2,2),(2,-1),(-1,2),(-1,-1)]]
for s,R in [('modal',A),('scalar',B)]:
 for j in (4,8,9):
  f=lambda x:x if j!=8 else math.remainder(x,2*math.pi)
  for i in (289,340):
   z=[f(y[j]-c[j])for y,u,v,c in zip(*R)][:i+1]
   d=[f(y[j]-u[j]-v[j]+c[j])for y,u,v,c in zip(*R)][:i+1]
   print(s,j,i,max(map(abs,z)),max(map(abs,d)),z[-1],d[-1])
