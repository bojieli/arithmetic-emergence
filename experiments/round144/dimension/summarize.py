import json,cmath
data={}
for row in open('center.txt'):
 n,s,count,x,y,u,v=map(float,row.split())
 data[int(n),int(s)]=(complex(x,y),complex(u,v))
result=[]
for s in [6,12,24,48,96]:
 err=max(abs(x-y)/abs(z) for x,y,z in zip(data[32,s],data[64,s],data[0,0]))
 assert err<1e-7
 m=[a/b for a,b in zip(data[64,s],data[0,0])]
 def rec(x):return dict(abs_error=abs(x-1),intensity=abs(x)**2,phase=cmath.phase(x))
 result.append(dict(sigma=s,order_difference=err,rest=rec(m[0]),moving=rec(m[1]),differential_phase=cmath.phase(m[1]/m[0])))
print(json.dumps(result,indent=2))
for z,row in zip(data[0,0],open('direct.txt')):
 assert abs(z-complex(*map(float,row.split())))<1e-11
