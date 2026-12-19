exec(open('score.py').read().split('for l in (10,20,30)')[0])
for name in ['data20','step2','step4']:
 rows=[list(map(float,l.split()))for l in open(name+'.txt')]
 R=[[r[6:9] for r in rows if r[2]==1 and r[3]==.5 and r[1]==s]for s in range(71,83)]
 if name=='data20':orig=[a[0] for a in R]
 assert orig==[a[0]for a in R]
 for t in range(1,5):
  v=[(sum(compute(8000,2700,a[t]))-sum(compute(8000,2700,a[0])))/8000 for a in R]
  print(name,t*40,mean(a[t][1]for a in R),mean(v),min(v),max(v),sum(b>.05 and a[t][1]>a[0][1]+5 for a,b in zip(R,v)))
