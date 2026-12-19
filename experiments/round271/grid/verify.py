from grid import *
rows=json.load(open('results.json'))
assert len(rows)==400 and all(not x.get('failed') for x in rows)
for x in rows:
 assert max(x[k]for k in ['E','match','div'])<1e-8
 assert len(x['transfers'])==5 and all(hypot(*y[-2:])>1e-4 for y in x['transfers'])
for j in range(0,len(rows),4):
 for i in range(4):assert abs(rows[j+i]['target']/rows[j]['target']-1)<1e-10
z=[x for x in rows if x['n']==512]
assert len({(t[0],t[1],t[2]%5)for x in z for t in x['transfers']})==125
for j in (2,3):assert max(abs(x['amp'][j]-int(x['a']==x['b']==0))for x in z)<.001
for j in (0,1,4):
 assert max(x['amp'][j]for x in z if x['a'] or x['b'])>.1
 assert max(abs(x['amp'][j]-z[i-i%4]['amp'][j])for i,x in enumerate(z))>.01
