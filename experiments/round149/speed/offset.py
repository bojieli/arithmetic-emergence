import json,math
data=json.load(open('results.json'))
select=lambda g,a,k:next(x for x in data if (x['g'],x['a'],x['k'])==(g,a,k))
delay=lambda a,k:select(.032,a,k)['age'][0]['measured']
bias=delay(2,0)-delay(-1,0)
rows=[]
for x in data:
 k=x['k']
 if x['a']!=2 or not k or x['g']!=.032: continue
 d=x['D'];q=x['Q']
 estimates=[delay(2,k),x['age'][1]['measured'],delay(2,k)-bias,delay(2,k)-bias-(delay(-1,k)-select(.032,-1,k)['D'])]
 rows.append([k,delay(2,k)-delay(-1,k)-bias,[(t/d,abs(t-d)<abs(d-q)/2,t-d,t-q)for t in estimates]])
for i,name in enumerate(['empty','matched','constant','same-speed control']):
 r=[x[-1][i]for x in rows]
 print(name,min(x[0]for x in r),max(x[0]for x in r),sum(x[1]for x in r),*[math.sqrt(sum(x[j]**2 for x in r)/len(r)) for j in [2,3]])
print('bias',bias,'residual',max(abs(r[1])for r in rows))
json.dump(rows,open('offset.json','w'),indent=1)
