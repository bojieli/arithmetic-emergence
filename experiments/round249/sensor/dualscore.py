from dual import *
from collections import defaultdict
subprocess.run(['shasum','-a','256','-c','dualcommit.sha256'],check=True)
keys=json.load(open('extrakey.json'))
keys+=json.load(open('freshkey.json'))
obs=json.load(open('extra.json'))+json.load(open('fresh.json'))
v=solve2([(j[0],*j[3:])for _,j,_,_ in keys])
v=[v[2*i+j[2]]for i,(_,j,_,_)in enumerate(keys)]
print('maximum reduced solver error',max(abs(y-z)for row,val in zip(obs,v,strict=True) for y,z in zip(row[-2:],val)))
print('peak',max(row[3]for row in keys))
def cls(lam):return 'blend'if lam<5e-6 else 'full'if lam>1-5e-6 else 'interior'
data=defaultdict(list)
for i,sd,idx,p,ok,cost,gap,pred in json.load(open('dual.json')):
 name,j,test,peak=keys[i]
 m,q,w,K,g,lam,eta,t=j
 errors=[abs(x-y) for x,y in zip(p,(m,K,g,lam,eta,t))]+[max(abs(x-y)for x,y in zip(pred,test))]
 joint=bool(g and errors[0]==0 and errors[1]<1e-8 and max(errors[2:4])<1e-5 and errors[5]<1e-4 and errors[6]<1e-10)
 data[sd,idx,g>0,i//72].append((ok,ok and joint,ok and not joint,joint,p[0]==m,cls(p[3])==cls(lam),errors))
 if not sd and ok and not joint:print('miss',i,idx,name,errors)
print('sigma index active panel N accepted accepted_joint false_accept forced_joint forced_m forced_class')
for k,rows in sorted(data.items()):
 print(*k,len(rows),*(sum(col)for col in list(zip(*rows))[:-1]))
 if k[0]==0 and k[2]:print('max accepted errors',list(map(max,zip(*(r[-1]for r in rows if r[0])))))
