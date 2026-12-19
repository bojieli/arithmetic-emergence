from math import log
D={};E=[]
for row in open('slope.log'):
 n,d,p,t,x=map(float,row.split());D[n,p,t,d]=x
for n,p,t,d in D:
 if d!=16384:continue
 expected=min(2*p-1,n-2)
 s=log(D[n,p,t,d/4]/D[n,p,t,d],4)
 a=abs(s-expected)
 E.append(a)
 if t==.05 or a>=.1:print(int(n),p,t,expected,round(s,6))
print('max error',max(E),'failed',sum(e>=.1 for e in E))
C={}
for row in open('cross.log'):
 n,d,x,scale,h,phase,y,ratio=map(float,row.split())
 C.setdefault((int(n),int(d),scale),{}).setdefault(h,[]).append(ratio)
for k,r in C.items():
 print(*k,*['%.4g..%.4g'%(min(v),max(v)) for v in r.values()])
