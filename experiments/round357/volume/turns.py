exec(open('score.py').read().split('for l in (10,20,30)')[0])
rows=[list(map(float,l.split()))for l in open('turn.txt')]
assert len(rows)==8120
p=exp(beta(2700,3700,42,100))
hit=sum(r[2]==2 and .42<=r[8]<.43 for r in rows)
print('new control',hit,8000*p,(hit-8000*p)/sqrt(8000*p*(1-p)))
for f in (0,1):
 R=[[r[6:9] for r in rows if r[2]==f and r[1]==s]for s in range(71,83)]
 S=[[sum(compute(8000,2700,b))/8000 for b in a]for a in R]
 assert all(a[1]==a[2] and a[0]==a[3]for a in S)
 print('filtered',f,'mean log volumes',*[mean(z)for z in zip(*S)])
 print('max change at turn',max(abs(i-j)for a in R for i,j in zip(a[1],a[2])))
 print('reverse error',max(float(l.split()[2])for l in open('errors.txt')if int(l.split()[1])==f))
 print('scrambled end minus turn',min(a[-1]-a[2]for a in S),max(a[-1]-a[2]for a in S))
